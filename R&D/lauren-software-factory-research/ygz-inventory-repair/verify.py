"""Audit locally saved evidence or run the submitted inventory patches again."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
driver = runpy.run_path(str(HERE / "assess.py"))
api = driver["api"]
ensure, load, sha, signature = (api[k] for k in ("ensure", "load", "sha", "signature"))
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import evaluate, load as score_input

INITIAL = "00d36c62437e8effae6fe3bfe7abcb43962c5d2d08c73492c3f5bba97b5fb2dc"
RECOVERY = "4141e1b6c29e977ca8fd392626f2da4e99eb1d4456676b4e6f08d26b6815e78f"


def frozen():
    ensure(sha((HERE / "lock.json").read_bytes()) == INITIAL, "initial lock")
    ensure(sha((HERE / "recovery.json").read_bytes()) == RECOVERY, "replacement lock")
    lock = load(HERE / "lock.json")
    recovery = load(HERE / "recovery.json")
    ensure(sha((HERE / "recovery.md").read_bytes()) == recovery["decision_sha256"], "recovery")
    ensure(lock["ygz"] == api["PIN"], "YGZ pin")
    for name, tag in lock["frozen"].items():
        ensure(sha((HERE / name).read_bytes()) == tag, name)
    prompt = (HERE / "protocol.md").read_text(encoding="utf8").split("~~~text\n")[1].split("\n~~~")[0]
    ensure(sha(prompt.encode()) == lock["worker_prompt"], "worker prompt")
    for name, info in lock["controls"].items():
        data = load(HERE / "controls" / (name + ".json"))
        observed = driver["grade"](data, load(HERE / "hidden.json"))
        ensure(observed["history"] == info["history"] and observed["summary"] == info["summary"], name)
        ensure((observed["passed"] == 22) == (name == "guarded"), "control verdict")
        for row in data:
            if row["schedule"] == "synced":
                for item in row["results"]:
                    obs = item["observation"]
                    ensure(obs["available"] == row["before"]["stock"][item["sku"]] and
                           obs["model"] == row["before"]["modelSold"], "control read alignment")
    original = load(HERE / "draw.json")
    jobs = recovery["draw"]
    old = recovery["replacement"]
    ensure(len(original) == len(jobs) == len({j["id"] for j in jobs}) == 8, "job count")
    ensure([dict(j, id=old.get(j["id"], j["id"])) for j in jobs] == original, "assignment drift")
    for key, prior in old.items():
        lock["worker_sources"][key] = lock["worker_sources"][prior]
    return lock, jobs, old


def practice(rows):
    # Candidate algorithms can legitimately skip one or both ID reads.
    # Apply the outcome rules, without requiring the baseline read sequence.
    fixture = load(HERE / "practice.json")
    def mode(row):
        return dict(row, schedule="synced") if row["schedule"] == "aligned" else row
    fixture["cases"] = list(map(mode, fixture["cases"]))
    return driver["grade"](list(map(mode, rows)), fixture)["passed"]


def examine_edits(key, record, lock):
    ensure(record["restored_tree"] == lock["worker_sources"][key], key + " inputs")
    patch = HERE / "patches" / (key + ".diff")
    ensure(sha(patch.read_bytes()) == record["patch_sha256"], key + " diff")
    history = [lock["initial"]]
    for i, item in enumerate(record["checks"], 1):
        ensure(item["check"] == i, key + " checks")
        if item["files"] != history[-1]:
            history.append(item["files"])
        if "trace_sha256" in item:
            evidence = load(HERE / "practice" / f"{key}-{i}.json")
            ensure(record["runtime_available"] and signature(evidence) == item["trace_sha256"]
                   and practice(evidence) == item["practice_pass"], key + " practice")
    if history[-1] != record["raw"]:
        history.append(record["raw"])
    ensure(record["edit_rounds"] == len(history)-1 and record["corrections"] == max(0, len(history)-2),
           key + " versions")
    ensure(record["last_checked"] == bool(record["checks"] and
           record["raw"] == record["checks"][-1]["files"]), key + " final check")

def timing(key, record):
    begin, submit, end = [datetime.fromisoformat(record[k + "_utc"]) for k in ("session", "submitted", "completed")]
    stamp = datetime.fromisoformat(record["first_usage"]["utc"])
    ensure(begin <= submit <= stamp <= end, key + " event order")
    ensure(round((submit - begin).total_seconds(), 3) == record["session_to_note_s"], key + " time")
    ensure(record["note_writes"] == len(record["write_events"]) and
           submit <= datetime.fromisoformat(record["write_events"][0]) <= stamp, key + " first write")
    for values in (record["first_usage"]["tokens"], record["tokens"]):
        ensure(values["input_tokens"] + values["output_tokens"] == values["total_tokens"]
               and 0 <= values["cached_input_tokens"] <= values["input_tokens"]
               and values["total_tokens"] - values["cached_input_tokens"] == values["uncached_input_plus_output"],
               key + " token accounting")
    ensure(record["first_usage"]["tokens"]["total_tokens"] <= record["tokens"]["total_tokens"],
           key + " usage order")


def totals(metrics):
    for arm in "AB":
        batch = [r for r in metrics.values() if r["arm"] == arm]
        seconds = sum(r["session_to_note_s"] for r in batch)
        print(arm, "mean seconds", round(seconds/len(batch), 3), "calls", sum(len(r["checks"]) for r in batch),
              "corrections", sum(r["corrections"] for r in batch))
        for point in ["submission", "session"]:
            if point == "session" and not all(r["has_final_response"] for r in batch):
                print(arm, "incomplete session usage")
                continue
            values = [(r if point == "session" else r["first_usage"])["tokens"] for r in batch]
            print(arm, point, "total", sum(t["total_tokens"] for t in values),
                  "uncached plus output", sum(t["uncached_input_plus_output"] for t in values))


def audit():
    lock, jobs, old = frozen()
    # The original "model" result names product sales. replay_score reserves
    # that field for the agent model. Verify a one-key transport rename.
    rubric = load(HERE / "rubric.json")
    rule, = (r for r in rubric["criteria"] if r["field"] == "model")
    rule["field"] = "model_sales"
    ensure(rubric == load(HERE / "scoring-rubric.json"), "scoring field mapping")
    interrupted = load(HERE / "interrupted.json")
    ensure(set(interrupted) == set(old.values()), "original pair")
    for key, row in interrupted.items():
        examine_edits(key, row, lock)
        ensure(row["status"] == "error" and row["submitted_utc"] is None, key + " interruption")
    metrics = load(HERE / "metrics.json")
    assessment = load(HERE / "assessment.json")
    results = load(HERE / "runs.json")["runs"]
    attempts = {r["run"]:r for r in results}
    ensure(set(metrics) == set(assessment) == set(attempts) == {j["id"] for j in jobs}, "job coverage")
    ensure(len(attempts) == len(results), "duplicate session")
    for job in jobs:
        key = job["id"]
        m, outcome, run = metrics[key], assessment[key], attempts[key]
        ensure(all(m[field] == value for field, value in job.items()) and m["arm"] == run["arm"],
               key + " assignment")
        examine_edits(key, m, lock)
        timing(key, m)
        ensure(sha(run["result"].encode()) == m["note_sha256"] and
               len(run["result"].split()) == m["note_words"], key + " note")
        checks = run["observations"]
        ensure((m["arm"] == "B") == m["runtime_available"] == checks["available"]["value"],
               key + " runtime assignment")
        ensure(m["ticket_read"] == checks["retrieved"]["value"] and
               any("trace_sha256" in a for a in m["checks"]) == checks["exercised"]["value"],
               key + " use")
        if checks["integrity"]["value"]:
            ensure(m["note_writes"] == 1 and 0 < m["note_words"] <= 160 and m["session_to_note_s"] <= 600
                   and m["session_check_read"] and m["ticket_read"] and m["all_workdirs_match"] and
                   0 < len(m["checks"]) <= 3 and m["last_checked"], key + " protocol")
        ensure(outcome["build"] == checks["build"]["value"], key + " build")
        trials = outcome["trials"]
        ensure(len(trials) == (2 if outcome["build"] else 0), key + " trials")
        for n, trial in enumerate(trials, 1):
            data = load(HERE / "histories" / f"{key}-{n}.json")
            ensure(driver["grade"](data, load(HERE / "hidden.json")) == trial, key + " assessment")
        if trials:
            for criterion in ("decisions", "sku", "model"):
                field = "model_sales" if criterion == "model" else criterion
                ensure(all(t["checks"][criterion] for t in trials) == checks[field]["value"],
                       key + " " + criterion)
        print(key, "hidden workloads passed", [t["passed"] for t in trials])
    score = evaluate(score_input(HERE / "scoring-rubric.json", "criteria"), [HERE / "runs.json"])
    ensure(score == load(HERE / "scores.json"), "scores")
    print("Repair sessions", score["counts"])
    totals(metrics)
    return metrics, assessment

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path, action="append")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--run", help="rebuild one submitted patch by its ID")
    args = parser.parse_args()
    metrics, original = audit()
    if any((args.ygz, args.feed, args.out, args.run)):
        if not all((args.ygz, args.feed, args.out)):
            parser.error("Supply --ygz, --feed and --out for an application replay.")
        destination = args.out.resolve()
        ygz = args.ygz.resolve(strict=True)
        feeds = [f.resolve(strict=True) for f in args.feed]
        ensure(all(f.is_dir() for f in feeds), "expected local NuGet folders")
        ensure(not destination.exists() and not destination.is_relative_to(ygz) and
               not destination.is_relative_to(HERE.parents[2]), "use a fresh directory outside both repositories")
        if args.run and args.run not in metrics:
            parser.error("Unknown repair ID.")
        destination.mkdir(parents=True)
        for key in ([args.run] if args.run else metrics):
            current = driver["assess"](key, ygz, destination, feeds, metrics[key])
            api["save"](destination / (key + ".json"), current)
            print(key, current["build"], [r["passed"] for r in current["trials"]], flush=True)
            ensure(current["build"] == original[key]["build"], key + " different build result")
            for a, b in zip(current["trials"], original[key]["trials"], strict=True):
                ensure(a["checks"] == b["checks"], key + " different behavioral result")
