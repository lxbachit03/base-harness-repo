"""Audit saved observations without agents or services. Optionally rerun individual repairs."""
from pathlib import Path
import argparse
from datetime import datetime
import runpy
import sys

HERE = Path(__file__).resolve().parent
review = runpy.run_path(str(HERE / "assess.py"))
lab, judge = review["lab"], review["judge"]
ensure, load, sha, signature = (lab[k] for k in ("ensure", "load", "sha", "signature"))
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import evaluate, load as score_input

LOCK = "d9f1c779b3c3920511c0e5b4638ca8027fa3923c7d72e7d0602500244456b746"
RECOVERY = "4ca8262fcb504a06a9e6c2f22b2c27c85cd3254151c850e1eb231e010ed52bb2"


def frozen():
    ensure(sha((HERE/"lock.json").read_bytes()) == LOCK, "initial lock")
    lock = load(HERE/"lock.json")
    ensure(lock["ygz"] == lab["PIN"], "source pin")
    for name, tag in lock["frozen"].items():
        ensure(sha((HERE/name).read_bytes()) == tag, name)
    prompt = (HERE/"protocol.md").read_text(encoding="utf8").split("~~~text\n")[1].split("\n~~~")[0]
    ensure(sha(prompt.encode()) == lock["worker_prompt"], "prompt")
    for name, info in lock["controls"].items():
        data = load(HERE/"controls"/(name+".json"))
        fixture = load(HERE/("hidden.json" if name in ("positive","negative") else "practice.json"))
        results = judge["grade"](data, fixture)
        ensure(signature(data) == info["history"] and [r["passed"] for r in results] == info["summary"], name)
        ensure(all(r["planned"] == r["stops"] for r in results), name + " missing injection")
    return lock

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



def versions(key, m, lock):
    ensure(m["restored_tree"] == lock["worker_sources"][key], key + " input changes")
    history = [lock["initial"]]
    for i, row in enumerate(m["checks"], 1):
        ensure(i == row["check"], key + " ordinal")
        if row["files"] != history[-1]:
            history.append(row["files"])
        if "trace_sha256" in row:
            data = load(HERE/"practice"/f"{key}-{i}.json")
            grades = judge["grade"](data, load(HERE/"practice.json"))
            ensure(signature(data) == row["trace_sha256"] and
                   sum(r["passed"] for r in grades) == row["practice_pass"], key + " practice data")
    if history[-1] != m["raw"]:
        history.append(m["raw"])
    ensure(m["edit_rounds"] == len(history)-1 and m["corrections"] == max(0,len(history)-2),
           key + " corrections")
    ensure(m["last_checked"] == bool(m["checks"] and m["raw"] == m["checks"][-1]["files"]),
           key + " last checked")
    for item in [r["patch"] for r in m["checks"]] + [m["final"]]:
        ensure(sha((HERE/"patches"/item["file"]).read_bytes()) == item["sha256"], key + " patch")
        ensure(set(item["files"]) == set(lock["initial"]), key + " patch scope")
    ensure(m["submitted"] == m["final"]["files"], key + " submitted source")


def audit():
    lock = frozen()
    ensure(sha((HERE/"recovery.json").read_bytes()) == RECOVERY, "recovery lock")
    retry = load(HERE/"recovery.json")
    ensure(sha((HERE/"recovery.md").read_bytes()) == retry["decision_sha256"], "recovery decision")
    jobs = retry["draw"]
    old = retry["replacement"]
    ensure([dict(j, id=old.get(j["id"], j["id"])) for j in jobs] == load(HERE/"draw.json"),
           "assignment drift")
    interrupted = load(HERE/"interrupted.json")
    ensure(set(interrupted) == set(old.values()), "interrupted attempts")
    for key, prior in old.items():
        lock["worker_sources"][key] = lock["worker_sources"][prior]
        item = interrupted[prior]
        ensure(item["submitted_utc"] is None and item["status"] == "error", prior + " interrupted")
        if item["edit_rounds"]:
            versions(prior, item, lock)
        else:
            ensure(item["raw"] == lock["initial"] and item["restored_tree"] == lock["worker_sources"][prior],
                   prior + " original source")
    metrics = load(HERE/"metrics.json")
    results = load(HERE/"assessment.json")
    runs = load(HERE/"runs.json")["runs"]
    by_id = {r["run"]:r for r in runs}
    ensure(len(jobs) == len(metrics) == len(runs) == 8, "sessions")
    ensure(set(metrics) == set(results) == set(by_id) == {j["id"] for j in jobs}, "coverage")
    for job in jobs:
        key = job["id"]
        m, run, assessment = metrics[key], by_id[key], results[key]
        ensure(all(m[label] == val for label,val in job.items()) and run["arm"] == m["arm"], key + " arm")
        versions(key, m, lock)
        timing(key, m)
        ensure(sha(run["result"].encode()) == m["note_sha256"] and len(run["result"].split()) == m["note_words"],
               key + " note")
        obs = run["observations"]
        ensure(obs["available"]["value"] == m["runtime_available"] == (job["arm"] == "B") and
               obs["retrieved"]["value"] == m["ticket_read"] and
               obs["exercised"]["value"] == any("trace_sha256" in x for x in m["checks"]), key + " exposure")
        if obs["integrity"]["value"]:
            ensure(m["session_to_note_s"] <= 720 and 0 < m["note_words"] <= 180 and m["note_writes"] == 1 and
                   m["ticket_read"] and m["session_check_read"] and m["all_workdirs_match"] and
                   1 <= len(m["checks"]) <= 3 and m["last_checked"], key + " integrity")
        for name, meta in [("first", m["checks"][0]["patch"]), ("final", m["final"])]:
            row = assessment[name]
            ensure(meta["file"] == row["patch"] and row["build"] == (not row["errors"]), key + " version")
            if row["build"]:
                history = load(HERE/"histories"/(key+"-"+name+".json"))
                calculated = review["evaluate"](history)
                ensure(all(row[k] == v for k,v in calculated.items()), key + " " + name + " assessment")
        last = assessment["final"]
        ensure(last["build"] == obs["build"]["value"], key + " build")
        if last["build"]:
            ensure(all(obs[k]["value"] == v for k,v in last["criteria"].items()), key + " criteria")
        print(key, *[assessment[s].get("passed", "compile error") for s in ("first","final")])
    score = evaluate(score_input(HERE/"rubric.json", "criteria"), [HERE/"runs.json"])
    ensure(score == load(HERE/"scores.json"), "scores")
    print(score["counts"])
    totals(metrics)
    return metrics, results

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
            current = review["run"](key, ygz, destination, feeds, metrics[key])
            for name in ("first","final"):
                now, expected = current[name], original[key][name]
                ensure(now["build"] == expected["build"], key + " build changed")
                if now["build"]:
                    ensure({x["name"]:x["passed"] for x in now["cases"]} ==
                           {x["name"]:x["passed"] for x in expected["cases"]},
                           key + " " + name + " changed outcomes")
