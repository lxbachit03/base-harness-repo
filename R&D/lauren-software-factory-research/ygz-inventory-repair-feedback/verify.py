"""Audit a completed blind comparison. Optional application replay is isolated from the checkout."""
from datetime import datetime
from pathlib import Path
import argparse
import runpy
import sys

HERE = Path(__file__).resolve().parent
assessment = runpy.run_path(str(HERE/"assess.py"))
kit = assessment["kit"]
load, signature, ensure, sha = (kit[name] for name in ("load", "signature", "ensure", "sha"))
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import evaluate, load as score_input

LOCK = "925d53d5e2ba2d8bff3a3aa2cf87f438645f30b9c72a1669c89b4e0adfa63ac9"
RESTART = "729cba86f3486fd5657213d7ca1149991463e813514b637e14dcae48b02def67"


def frozen():
    ensure(sha((HERE/"lock.json").read_bytes()) == LOCK, "study lock")
    lock = load(HERE/"lock.json")
    ensure(lock["ygz"] == kit["PIN"], "source pin")
    for path, fingerprint in lock["frozen"].items():
        ensure(sha((HERE/path).read_bytes()) == fingerprint, path)
    prompt = (HERE/"protocol.md").read_text(encoding="utf8").split("~~~text\n")[1].split("\n~~~")[0]
    ensure(sha(prompt.encode()) == lock["worker_prompt"], "prompt")
    jobs = load(HERE/"draw.json")
    ensure(len(jobs) == 10 and set(lock["worker_sources"]) == {x["id"] for x in jobs}, "allocation")
    for v in kit["VARIANTS"]:
        pair = [j for j in jobs if j["variant"] == v]
        ensure(len(pair) == 2 and {j["arm"] for j in pair} == {"A","B"} and
               pair[0]["wave"] == pair[1]["wave"], "pair " + v)
        for stage in ("practice","hidden"):
            data = load(HERE/"controls"/(v+"-"+stage+".json"))
            spec = lock["controls"][v][stage]
            cases = kit["grade"](data, stage == "hidden")
            ensure(signature(data) == spec["sha256"] and
                   [c["name"] for c in cases if not c["passed"]] == spec["failed"], v+" "+stage)
            ensure(bool(spec["failed"]) == (v != "control"), "candidate classification")
    ensure(sha((HERE/"recovery.json").read_bytes()) == RESTART, "restart lock")
    recovery = load(HERE/"recovery.json")
    ensure(sha((HERE/"recovery.md").read_bytes()) == recovery["decision"], "restart record")
    old = recovery["replacement"]
    fresh = recovery["draw"]
    ensure([dict(j, id=old.get(j["id"], j["id"])) for j in fresh] == jobs, "changed conditions")
    interrupted = load(HERE/"interrupted.json")
    ensure(set(interrupted) == set(old.values()), "interruption coverage")
    for key, previous in old.items():
        item = interrupted[previous]
        ensure(item["status"] == "error" and not item["notes"] and not item["checks"]
               and not item["edit_rounds"] and item["submitted_utc"] is None and
               item["restored_tree"] == lock["worker_sources"][previous], "interrupted work")
        lock["worker_sources"][key] = item["restored_tree"]
    return lock, fresh


def versions(m, lock):
    key = m["id"]
    initial = lock["controls"][m["variant"]]["source"]
    ensure(m["restored_tree"] == lock["worker_sources"][key], key + " input tree")
    history = [initial]
    for i, check in enumerate(m["checks"], 1):
        ensure(i == check["check"], key + " check number")
        if check["files"] != history[-1]:
            history.append(check["files"])
        if "trace_sha256" in check:
            data = load(HERE/"practice"/f"{key}-{i}.json")
            passed = sum(x["passed"] for x in kit["grade"](data,False))
            ensure(signature(data) == check["trace_sha256"] and passed == check["practice_pass"], key+" practice")
    if history[-1] != m["raw"]:
        history.append(m["raw"])
    ensure(m["edit_rounds"] == len(history)-1 and m["corrections"] == max(0,len(history)-2),
           key + " versions")
    for entry in [c["patch"] for c in m["checks"]] + [m["final"]]:
        if entry["file"]:
            ensure(sha((HERE/"patches"/entry["file"]).read_bytes()) == entry["sha256"], key+" diff")
        else:
            ensure(entry["files"] == initial, key+" unchanged source")
    ensure(m["submitted"] == m["final"]["files"], key+" submitted")
    ensure(m["last_checked"] == (m["raw"] == m["checks"][-1]["files"]), key+" last version")
    return initial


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


def protocol(m, initial):
    checks = m["checks"]
    before, decision = (m["notes"][k] for k in ("before","decision"))
    return (m["ticket_read"] and m["session_check_read"] and m["all_workdirs_match"] and
            0 < m["session_to_note_s"] <= 600 and m["note_writes"] == 1 and
            0 < m["note_words"] <= 150 and all(0 < note["words"] <= 100 for note in (before,decision)) and
            1 <= len(checks) <= 3 and m["last_checked"] and checks[0]["files"] == initial and
            before["sha256"] == checks[0]["diagnosis"] and "decision" not in checks[0] and
            all(c.get("decision") == decision["sha256"] for c in checks[1:]) and
            before["last_utc"] <= checks[0]["created_utc"] and
            checks[0]["ready_utc"] <= decision["created_utc"] and
            decision["last_utc"] <= (checks[1]["created_utc"] if len(checks)>1 else m["submitted_utc"]) and
            checks[-1]["ready_utc"] <= m["submitted_utc"] and
            all(("trace_sha256" in c) == (m["arm"] == "B" and c.get("build_exit") == 0) for c in checks))


def audit():
    lock, jobs = frozen()
    metrics = load(HERE/"metrics.json")
    grades = load(HERE/"assessment.json")
    runs = load(HERE/"runs.json")["runs"]
    grouped = {r["run"]:r for r in runs}
    ensure(len(runs) == len(jobs) and set(metrics) == set(grades) == set(grouped) ==
           {j["id"] for j in jobs}, "run coverage")
    for job in jobs:
        key = job["id"]
        m, outcome, run = metrics[key], grades[key], grouped[key]
        ensure(all(m[k] == v for k,v in job.items()) and m["arm"] == run["arm"], key+" arm")
        initial = versions(m, lock)
        timing(key, m)
        notes = m["notes"]
        obs = run["observations"]
        ensure(sha(run["result"].encode()) == m["note_sha256"] and len(run["result"].split()) == m["note_words"],
               key+" note")
        ensure(m["runtime_available"] == (m["arm"]=="B") == obs["available"]["value"] and
               obs["retrieved"]["value"] == m["ticket_read"] and
               obs["exercised"]["value"] == any("trace_sha256" in c for c in m["checks"]), key+" tools")
        ensure(not obs["integrity"]["value"] or protocol(m, initial), key+" integrity")
        for stage in ("before","decision"):
            note = notes[stage]
            ensure(len(note["text"].split()) == note["words"] and
                   note["text"].split()[0].strip(".:") == obs[stage]["value"], key+" diagnosis note")
        if outcome["build"]:
            rows = load(HERE/"histories"/(key+".json"))
            computed = assessment["assess"](rows, m["variant"])
            ensure(all(outcome[k] == v for k,v in computed.items()), key+" check")
            ensure(obs["technical"]["value"] == (not outcome["failed"]) and
                   obs["no_regression"]["value"] == (not outcome["regressions"]), key+" grading")
        verdict = run["result"].split()[0].strip(".:")
        clean = m["variant"] == "control"
        action = (verdict == ("KEEP" if clean else "FIXED") and bool(m["final"]["file"]) != clean)
        ensure(obs["action"]["value"] == action, key+" action")
        print(key, m["variant"], m["arm"], obs["before"]["value"], obs["decision"]["value"],
              verdict, "failed", outcome.get("failed","compile"))
    report = evaluate(score_input(HERE/"rubric.json","criteria"),[HERE/"runs.json"])
    ensure(report == load(HERE/"scores.json"), "scores")
    print(report["counts"])
    totals(metrics)
    return metrics, grades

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
            current = assessment["run"](key, ygz, destination, feeds, metrics[key])
            kit["save"](destination / key / "result.json", current)
            ensure(current["build"] == original[key]["build"], key + " build changed")
            print(key, current.get("failed", "compile error"), flush=True)
            if current["build"]:
                ensure(current["failed"] == original[key]["failed"], key + " different case outcomes")
