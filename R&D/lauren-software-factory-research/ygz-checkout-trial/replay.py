"""Rebuild the two checkout variants in separate copies. No Agent session is launched."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "formal-methods-skills-research/research_notes/ygz-checkout-recovery"
CAP = runpy.run_path(str(OLD / "capture.py"))
CHECK = runpy.run_path(str(OLD / "verify.py"))["check"]
CLAIMS = Path("Services/Discount/YGZ.Discount.Infrastructure/Persistence/CouponClaims.cs")
SELECT = "SELECT order_id FROM coupon_claims WHERE state='held' AND retry_at<=now()"
FILTER = SELECT + " AND payload IS NOT NULL"
SCENARIOS = ("lost-before", "lost-after", "lost-rejected", "unknown")


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf8", newline="\n")


def replace_once(text, source, replacement):
    if text.count(source) != 1:
        raise ValueError("unexpected source for " + source)
    return text.replace(source, replacement)


# Both variants use the same integration observer. Keep Basket offline while
# sampling the independent recovery worker. A client retry can mask a missed scan.
def instrument(root):
    path = root / "Observer/Observe.cs"
    code = path.read_text(encoding="utf-8-sig")
    marker = "var inputs=new List<(string label, Actor actor, Guid coupon, HttpReply pending,string parked)>();"
    code = replace_once(code, marker, marker + '''
async Task<Dictionary<string,object>> Snapshot()
{
    var result = new Dictionary<string,object>();
    foreach (var x in inputs.Where(x=>x.label.StartsWith("lost-") || x.label=="unknown"))
    {
        await using var cmd = new NpgsqlCommand(
            "SELECT payload IS NOT NULL, retry_at <= now() FROM coupon_claims WHERE order_id=@id",dc);
        cmd.Parameters.AddWithValue("id",x.actor.Key);
        bool payload, dueForScan;
        await using (var reader = await cmd.ExecuteReaderAsync())
        {
            if (!await reader.ReadAsync()) throw new InvalidOperationException("claim not found");
            payload = reader.GetBoolean(0);
            dueForScan = reader.GetBoolean(1);
        }
        result[x.label] = new { status=await Receipt(x.actor), remaining=await Left(x.coupon),
            due=await ReadTotal(x.actor), basket=(await Job(x.actor))!.Status,
            parked=await Cart(x.actor), payload, dueForScan };
    }
    return result;
}
object? beforeScan=null, beforeBasket=null;
''')
    marker = "    host.BlockOrder=unknown.actor.Key;"
    code = replace_once(code, marker, "    beforeScan = await Snapshot();\n" + marker)
    # Preserve the lost-after observation and its original external verifier.
    # Waiting on this answer inside the producer would hide the rest of a failing run.
    code = replace_once(code, 'inputs.Where(x=>x.label.StartsWith("lost-"))',
                        'inputs.Where(x=>x.label is "lost-before" or "lost-rejected")')
    marker = '        },"autonomous Held scan");'
    code = replace_once(code, marker, marker + '\n        await Task.Delay(4500);')
    marker = "    var dispatcher=ActivatorUtilities.CreateInstance<CheckoutDispatcher>(root);"
    code = replace_once(code, marker, "    beforeBasket = await Snapshot();\n" + marker)
    code = replace_once(code, "cases,recovery,host.ProviderCalls",
                        "cases,beforeScan,recovery,beforeBasket,host.ProviderCalls")
    path.write_text(code, encoding="utf8", newline="\n")


def configure(root, filtered):
    path = root / CLAIMS
    source = path.read_text(encoding="utf-8-sig")
    if filtered:
        path.write_text(replace_once(source, SELECT, FILTER), encoding="utf8", newline="\n")
    return hashlib.sha256(path.read_text(encoding="utf-8-sig").encode()).hexdigest()


def capture(root, feeds, filtered):
    source_hash = configure(root, filtered)
    CAP["build"](root, feeds)
    result = CAP["PG"]["observe"](root)
    save(root / "trace.json", result)
    print("Captured", len(result["cases"]), "cases for", source_hash, flush=True)
    return result


def load(path):
    return json.loads(path.read_bytes())


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def normalize(data):
    # Either customer may win the race. Keep all outcome fields and compare
    # them by role. Retry timestamps only matter for a still outstanding hold.
    out = json.loads(json.dumps(data))
    for case in out["cases"]:
        if case["label"] in ("raceA", "raceB"):
            case["label"] = "race-" + case["poll"]["State"]
    out["cases"].sort(key=lambda r: r["label"])
    for phase in ("beforeScan", "beforeBasket"):
        for claim in out.get(phase, {}).values():
            if phase == "beforeScan" or claim["status"] != "held":
                claim.pop("dueForScan")
    return out


def grade(data, variant, gold):
    # Keep the original oracle. A failing control must have precisely the two
    # held samples below, with identical terminal outcomes and all other fields.
    try:
        CHECK(data)
        outcome = "PASS"
    except ValueError as exc:
        outcome = str(exc)
    expected = normalize(gold)
    if variant == "filtered":
        require(outcome == "autonomous recovery lost-after", outcome)
        expected["recovery"]["lost-after"]["status"] = "held"
        entry = expected["beforeBasket"]["lost-after"]
        entry.update(status="held", dueForScan=True)
    else:
        require(variant == "reference" and outcome == "PASS", outcome)
    require(normalize(data) == expected, "unexpected difference in " + variant)
    return outcome


def inspect_reference(gold):
    CHECK(gold)
    for key in SCENARIOS:
        first = gold["beforeScan"][key]
        require(first["status"] == "held" and first["remaining"] == 0 and first["basket"] == "Pending",
                key + " initial hold")
        require(first["due"] == (199 if key == "lost-after" else None)
                and first["payload"] == (key != "lost-after"), key + " initial order")
        later = gold["beforeBasket"][key]
        released = key == "lost-rejected"
        require(later["status"] == ("released" if released else "confirmed") and
                later["remaining"] == int(released) and later["basket"] == "Pending" and
                later["due"] == (None if released else 199), key + " independent retry")
    old = normalize(load(OLD / "evidence/observed.json"))
    current = normalize(gold)
    for field in ("cases", "recovery", "Schedules", "ProviderCalls"):
        require(current[field] == old[field], field + " changed from original recovery experiment")


def audit():
    import sys
    sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
    from replay_score import evaluate, load as load_scores

    lock = load(HERE / "lock.json")
    recovery = load(HERE / "recovery.json")
    require(hashlib.sha256((HERE / "probe.py.txt").read_bytes()).hexdigest() == lock["driver_sha256"],
            "review driver changed")
    require(hashlib.sha256((HERE / "interruption.md").read_bytes()).hexdigest() == recovery["record"],
            "recovery plan changed")
    gold = load(HERE / "traces/reference.json")
    inspect_reference(gold)
    grade(load(HERE / "traces/filtered.json"), "filtered", gold)
    metrics = load(HERE / "metrics.json")
    draw = {r["id"]: r for r in load(HERE / "draw.json")}
    mapping = recovery["copy_of"]
    require(set(metrics) == set(draw) | set(mapping), "missing or extra attempt")
    for key, result in metrics.items():
        source = mapping.get(key, key)
        row = draw[source]
        require((row["patch"], row["arm"]) == (result["patch"], result["arm"]), key + " condition")
        require(result["tree_after"] == lock["tree_sha256"][source], key + " input snapshot")
        for field in ("source", "assembly"):
            require(result[field] == lock["profiles"][row["patch"]][field], key + " " + field)
        path = HERE / "traces" / (key + ".json")
        if path.exists():
            require(grade(load(path), row["patch"], gold) == result["oracle"], key + " trace")
        else:
            require(result["status"] != "completed", key + " missing trace")
        usage = result["tokens"]
        if usage:
            require(usage["input_tokens"] + usage["output_tokens"] == usage["total_tokens"]
                    and usage["total_tokens"] - usage["cached_input_tokens"] ==
                    usage["uncached_input_plus_output"], key + " token totals")
    for name, ids in [("primary", set(draw)), ("supplement", set(metrics) - set(mapping.values()))]:
        runs = HERE / (name + "-runs.json")
        require({r["run"] for r in load(runs)["runs"]} == ids, name + " run IDs")
        for r in load(runs)["runs"]:
            m = metrics[r["run"]]
            require((r["status"], r["arm"]) == (m["status"], m["arm"]), r["run"])
            if r["status"] == "completed":
                expected = "PASS" if m["oracle"] == "PASS" else "FAIL"
                require((r["result"].split()[0] == expected) ==
                        r["observations"]["correct_verdict"]["value"], r["run"] + " decision")
        score = evaluate(load_scores(HERE / "rubric.json", "criteria"), [runs])
        require(score == load(HERE / (name + "-scores.json")), name + " scoring")
        print(name, score["counts"], flush=True)


def replay(source, feeds, out):
    lock = load(HERE / "lock.json")
    require(lock["ygz"] == CAP["PG"]["PIN"], "wrong source revision")
    for name, sha in {**lock["trial"], "draw.json": lock["assignment_sha256"]}.items():
        require(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == sha, name)
    require(not out.is_relative_to(HERE.parents[2]) and not out.is_relative_to(source),
            "choose a fresh output folder outside the checkout")
    out.mkdir(parents=True)
    root = CAP["checkout"](source, out)
    gold = load(HERE / "traces/reference.json")
    inspect_reference(gold)
    for variant in ("reference", "filtered"):
        folder = out / variant
        require(CAP["prepare"](root, folder) == lock["original_build"], "wrong build inputs")
        instrument(folder)
        require(hashlib.sha256((folder / "Observer/Observe.cs").read_bytes()).hexdigest() ==
                lock["observer_sha256"], "observer mismatch")
        data = capture(folder, feeds, variant == "filtered")
        require(hashlib.sha256((folder / CLAIMS).read_text(encoding="utf-8-sig").encode()).hexdigest()
                == lock["profiles"][variant]["source"], "wrong service code")
        decision = grade(data, variant, gold)
        require(decision == lock["profiles"][variant]["grade"], "different fault")
        command = ["node", "--experimental-strip-types", OLD / "client-replay.mjs", root, folder / "trace.json"]
        client = json.loads(subprocess.check_output(command, timeout=30))
        require(client == {"polled": 14, "confirmed": 8, "failed": 6}, "client")
        print(variant, decision, client, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path, required=True)
    parser.add_argument("--feed", type=Path, required=True, action="append")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    audit()
    replay(args.ygz.resolve(strict=True), [d.resolve(strict=True) for d in args.feed], args.out.resolve())
