"""Audit #223's late allocation, diagnoses, workload evidence and comparisons."""
import argparse
from datetime import datetime
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "ygz-inventory-repair-feedback"
FIRST = HERE.parent / "ygz-inventory-feedback-medium"
SECOND = HERE.parent / "ygz-inventory-medium-replication"
LOCK = "5fe85784540dca12324c73f48bb27c9c4e11f8253f6d2d0fdba3532dfdc2df95"
NOTES = "6c1516d0b4cf52fae1b6b3a4727ae4f993f9860e07ac4b956d76deeee4fc33ee"
ALLOCATION = "a9d94ff8f32cb544b65152a29eae0d7143069d10291f23f8706c2302576a1720"
RELEASED = "b892838f878d9066484d86515696fe1f69f2b1abaaa355796a6d9dc71da2b1b2"
GENERATOR = "9e82bf331514ef9aceaee1d34293d90565329697d37e26d341df489589ed03ab"


def module(path):
    spec = spec_from_file_location("inventory_" + path.stem, path)
    instance = module_from_spec(spec)
    spec.loader.exec_module(instance)
    return instance


# Private instances prevent changes to earlier trials. Reuse their source,
# time and scoring checks with this trial's evidence and split time budget.
trial = module(FIRST / "verify.py")
trial.HERE = trial.artifacts.HERE = trial.assessment.HERE = HERE
assessment = trial.assessment
load, ensure, sha = trial.load, trial.ensure, trial.sha
signature = assessment.signature
parse = datetime.fromisoformat


def frozen():
    for path, expected in (("lock.json", LOCK), ("initial.json", NOTES), ("draw.py", GENERATOR),
                           ("allocation.json", ALLOCATION), ("released.json", RELEASED)):
        ensure(sha((HERE / path).read_bytes()) == expected, path)
    lock = load(HERE / "lock.json")
    for folder, entries in [(HERE, lock["frozen"]), (BASE, lock["baseline"])] + [
            (HERE.parent / directory, tags) for directory, tags in lock["references"].items()]:
        for filename, tag in entries.items():
            ensure(sha((folder / filename).read_bytes()) == tag, str(folder / filename))
    old, previous = trial.previous.frozen()
    ensure(lock["controls"] == old["controls"] and lock["ygz"] == old["ygz"]
           and lock["archived_base"] == old["base"], "reference")
    ensure((BASE / "hidden.json").read_bytes() == (HERE / "hidden.json").read_bytes(), "workloads")
    startup = load(HERE / "startup.json")
    ensure(sha((HERE / "initial.md").read_bytes()) == startup["ticket.md"], "task text")
    ensure(all(p == "AGENTS.md" or p == "ticket.md" or p.startswith(
        ("docs-harness/", "docs/raw-requirements/", "harness-improvements/", ".agents/skills/harness-check/"))
        for p in startup), "unexpected initial file")
    sealed = load(HERE / "initial.json")
    draw = load(HERE / "allocation.json")
    release = load(HERE / "released.json")
    pairs = load(HERE / "pairs.json")
    ids = {job["id"] for job in pairs}
    ensure(len(ids) == len(pairs) == 10 and ids == set(sealed["notes"]) == set(release), "coverage")
    ensure(draw["initial"] == NOTES and parse(sealed["at"]) < parse(draw["drawn"]), "draw order")
    ensure(type(draw["bits"]) is int and 0 <= draw["bits"] < 32, "five bits")
    side = module(HERE / "draw.py").side
    jobs = [dict(job, arm=side(job, draw["bits"])) for job in pairs]
    ensure(jobs == draw["jobs"], "arm allocation")
    ensure(sorted((j["wave"], j["arm"]) for j in jobs) ==
           [(w, a) for w in range(1, 6) for a in "AB"], "paired assignments")
    sources = {}
    for j in jobs:
        key = j["id"]
        note = sealed["notes"][key]
        ready = release[key]
        origin, = [p for p in previous if (p["wave"], p["arm"]) == (j["wave"], j["arm"])]
        ensure(origin["variant"] == j["variant"] and ready["reference"] == origin["id"], key+" pair")
        expected = lock["controls"][j["variant"]]
        ensure(signature({**startup, **expected["source"]}) == j["input_sha256"] == note["files"],
               key+" restricted input")
        ensure(parse(note["session_utc"]) <= parse(note["created_utc"]) <= parse(note["last_utc"])
               <= parse(note["write_events"][0]) <= parse(note["completed"]) <= parse(sealed["at"]),
               key+" diagnosis order")
        ensure(len(note["write_events"]) == 1 and 0 < note["words"] <= 100, key+" diagnosis")
        ensure(parse(draw["drawn"]) < parse(ready["began"]) <= parse(ready["ready"]), key+" release")
        ensure(ready["packages"] == expected["packages"] and
               ready["worker_source"] == old["worker_sources"][origin["id"]], key+" release tree")
        sources[key] = ready["worker_source"]
    return dict(lock, worker_sources=sources), jobs


def protocol(m, initial):
    # #220 tested one continuous 600-second session. The pause for the
    # other diagnoses and random assignment is outside the active budget.
    return (0 < m["phase1_s"] <= 180 and 0 < m["phase2_s"] <= 420
            and trial.previous.protocol(dict(m, session_to_note_s=m["active_s"]), initial))


def timing(key, m):
    trial.previous.timing(key, m)
    original = load(HERE / "initial.json")["notes"][key]
    released = load(HERE / "released.json")[key]
    ensure(m["session_utc"] == original["session_utc"] and m["initial_end"] == original["completed"],
           key+" first turn")
    ensure(all(m["notes"]["before"][k] == original[k] for k in
               ("text", "words", "sha256", "created_utc", "last_utc", "write_events")), key+" sealed diagnosis")
    ensure(parse(released["ready"]) < parse(m["resumed"]) <= parse(m["checks"][0]["created_utc"]),
           key+" premature check")
    first = round((parse(m["initial_end"]) - parse(m["session_utc"])).total_seconds(), 3)
    second = round((parse(m["submitted_utc"]) - parse(m["resumed"])).total_seconds(), 3)
    ensure((first, second, round(first + second, 3)) == (m["phase1_s"], m["phase2_s"], m["active_s"]),
           key+" split timing")
    ensure(0 < original["tokens"] == m["initial_tokens"] < m["first_usage"]["tokens"]["total_tokens"],
           key+" cumulative usage")


def comparison():
    metrics = load(HERE / "metrics.json")
    runs = load(HERE / "runs.json")["runs"]
    groups = {}
    for arm in "AB":
        g = trial.summarize(HERE, "medium", arm)
        batch = [m for m in metrics.values() if m["arm"] == arm]
        g["elapsed_s"] = g.pop("seconds")
        for field in ("active_s", "phase1_s", "phase2_s"):
            g[field] = round(sum(m[field] for m in batch) / len(batch), 5)
        g["seconds"] = g["active_s"]
        g["initial_tokens"] = sum(m["initial_tokens"] for m in batch)
        g["after_assignment_tokens"] = g["tokens"] - g["initial_tokens"]
        g["opportunities"] = sum(not r["observations"]["initial_correct"]["value"]
                                  for r in runs if r["arm"] == arm)
        g["unsure"] = sum(r["observations"]["before"]["value"] == "UNSURE"
                          for r in runs if r["arm"] == arm)
        g["correction_rate"] = g["improved"] / g["opportunities"] if g["opportunities"] else None
        groups["223_"+arm] = g
        for study, root, effort in (("220", BASE, "max"), ("221", FIRST, "medium"), ("222", SECOND, "medium")):
            groups[study+"_"+arm] = trial.summarize(root, effort, arm)
    pairs = []
    for wave in range(1, 6):
        a, b = [next(m for m in metrics.values() if m["arm"] == arm and m["wave"] == wave) for arm in "AB"]
        left, right = trial.measures(a), trial.measures(b)
        delta = {k: round(right[k] - left[k], 5) for k in left if k != "seconds"}
        delta["active_s"] = round(b["active_s"] - a["active_s"], 3)
        delta["phase2_s"] = round(b["phase2_s"] - a["phase2_s"], 3)
        delta["after_assignment_tokens"] = delta["tokens"] - (b["initial_tokens"] - a["initial_tokens"])
        pairs.append(dict(variant=a["variant"], A=a["id"], B=b["id"], B_minus_A=delta,
                          identical_submission=a["submitted"] == b["submitted"]))
    return dict(groups=groups, pairs=pairs)


def audit():
    trial.frozen = frozen
    trial.protocol = protocol
    trial.timing = timing
    trial.comparison = comparison
    return trial.audit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path, action="append")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--run", help="replay only one #223 submission")
    args = parser.parse_args()
    metrics, grades = audit()
    if any((args.ygz, args.feed, args.out, args.run)):
        if not all((args.ygz, args.feed, args.out)):
            parser.error("Supply --ygz, --feed and --out to replay.")
        root = args.ygz.resolve(strict=True)
        feeds = [p.resolve(strict=True) for p in args.feed]
        dest = args.out.resolve()
        ensure(all(p.is_dir() for p in feeds), "use local feeds")
        ensure(not dest.exists() and not dest.is_relative_to(root)
               and not dest.is_relative_to(HERE.parents[2]), "use a new folder outside both checkouts")
        if args.run and args.run not in metrics:
            parser.error("Unrecognized submission.")
        dest.mkdir(parents=True)
        for key in ([args.run] if args.run else metrics):
            result = assessment.run(key, root, dest, feeds, metrics[key])
            assessment.kit["save"](dest / key / "result.json", result)
            ensure(result["build"] == grades[key]["build"] and
                   result.get("failed") == grades[key].get("failed"), "changed outcome " + key)
            print(key, result.get("failed", "compile error"), flush=True)
