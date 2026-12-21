"""Check the paired Astra 6.3 runs and optionally replay the submitted YGZ edits."""
import argparse
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import statistics

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "ygz-inventory-repair-feedback"
LOCK = "e18f9652f02812efeb5c88fb312581f5e2ed2a20e6da13bfa83b3e67e3eb770e"


def module(name):
    spec = spec_from_file_location("blind_" + name, BASE / (name + ".py"))
    instance = module_from_spec(spec)
    spec.loader.exec_module(instance)
    return instance


previous = module("verify")
load, ensure, sha = previous.load, previous.ensure, previous.sha
# Separate copies of the original helpers keep baseline validation independent.
# Only artifact lookup changes. Kit, workloads, compiler and grading stay in #220.
artifacts = module("verify")
artifacts.HERE = HERE
assessment = module("assess")
assessment.HERE = HERE
kit = assessment.kit
protocol, versions, timing = previous.protocol, artifacts.versions, previous.timing


def frozen():
    ensure(sha((HERE / "lock.json").read_bytes()) == LOCK, "replication lock")
    lock = load(HERE / "lock.json")
    for directory, key in ((BASE, "baseline"), (HERE, "frozen")):
        for path, tag in lock[key].items():
            ensure(sha((directory/path).read_bytes()) == tag, str(directory/path))
    old, assignments = previous.frozen()
    ensure(sha((HERE / "hidden.json").read_bytes()) == lock["baseline"]["hidden.json"],
           "different assessment scenarios")
    for field in ("controls", "worker_prompt", "ygz"):
        ensure(lock[field] == old[field], field)
    jobs = load(HERE / "draw.json")
    ensure(len(jobs) == len(set(lock["worker_sources"])) == len(lock["matched_to"]) == 10,
           "participant count")
    ensure({job["id"] for job in jobs} == set(lock["worker_sources"]), "participant ids")
    for job, original in zip(jobs, assignments, strict=True):
        key = job["id"]
        ensure(job == dict(original, id=key) and lock["matched_to"][key] == original["id"],
               key+" assignment changed")
        ensure(lock["worker_sources"][key] == old["worker_sources"][original["id"]], key+" input drift")
    return lock, jobs


def measures(m):
    return dict(tokens=m["first_usage"]["tokens"]["total_tokens"],
                uncached=m["first_usage"]["tokens"]["uncached_input_plus_output"],
                full=m["tokens"]["total_tokens"], uncached_full=m["tokens"]["uncached_input_plus_output"],
                seconds=m["session_to_note_s"], checks=len(m["checks"]), edits=m["edit_rounds"],
                corrections=m["corrections"], build_s=sum(c.get("build_seconds", 0) for c in m["checks"]),
                execution_s=sum(c.get("runtime_seconds", 0) for c in m["checks"]))


def summarize(directory, effort, arm):
    metrics = load(directory / "metrics.json")
    grades = load(directory / "assessment.json")
    scores = {r["run"]:r["verdict"] for r in load(directory / "scores.json")["runs"]}
    records = [r for r in load(directory / "runs.json")["runs"] if r["arm"] == arm]
    ensure(len(records) == 5, "incomplete arm")
    group = [metrics[r["run"]] for r in records]
    ensure(all(m["model"] == "gpt-6.3-astra" and m["effort"] == effort for m in group), "model or effort")
    counts = dict(initial=0, updated=0, repaired=0, false_alarm=0, control_kept=0,
                  improved=0, worsened=0, changed=0, fixed_cases=0, regressions=0,
                  passed_cases=0, passed_sessions=0)
    for r in records:
        key = r["run"]
        m, g = metrics[key], grades[key]
        flags = {k:o["value"] for k,o in r["observations"].items()}
        first, last = flags["initial_correct"], flags["diagnosis"]
        counts["improved"] += int(not first and last)
        counts["worsened"] += int(first and not last)
        counts["changed"] += int(flags["before"] != flags["decision"])
        if m["variant"] == "control":
            counts["false_alarm"] += int(flags["decision"] == "DEFECT")
            counts["control_kept"] += int(flags["action"] and flags["technical"])
        else:
            counts["initial"] += int(first)
            counts["updated"] += int(last)
            counts["repaired"] += int(flags["action"] and flags["technical"])
        counts["passed_sessions"] += int(scores[key] == "PASS")
        if g["build"]:
            counts["passed_cases"] += 15-len(g["failed"])
            counts["fixed_cases"] += len(g["fixed"])
            counts["regressions"] += len(g["regressions"])
    values = [measures(m) for m in group]
    for label in values[0]:
        col = [v[label] for v in values]
        counts[label] = round(statistics.mean(col), 5) if label in ("seconds","build_s","execution_s") else sum(col)
    return counts


def comparison():
    lock = load(HERE / "lock.json")
    metrics = load(HERE / "metrics.json")
    old = load(BASE / "metrics.json")
    groups = {effort+"_"+arm:summarize(directory, effort, arm)
              for directory, effort in ((BASE, "max"), (HERE, "medium")) for arm in "AB"}
    pairs = []
    for job in load(HERE/"draw.json"):
        key = job["id"]
        match = lock["matched_to"][key]
        a, b = old[match], metrics[key]
        ensure(all(a[x] == b[x] for x in ("wave","arm","variant","restored_tree")), "matched source")
        reference = measures(a)
        pairs.append(dict(variant=b["variant"], arm=b["arm"], wave=b["wave"],
                          medium=key, reference=match, identical_submission=b["submitted"] == a["submitted"],
                          delta={k:round(v-reference[k],5) for k,v in measures(b).items()}))
    return dict(groups=groups, pairs=pairs)


def audit():
    with redirect_stdout(StringIO()):
        previous.audit()
    lock, jobs = frozen()
    steps = [step for case in load(HERE / "hidden.json") for step in case["Steps"]]
    expected = (sum(map(len, steps)), sum("Stop" in cmd for step in steps for cmd in step))
    metrics = load(HERE/"metrics.json")
    grades = load(HERE/"assessment.json")
    results = load(HERE/"runs.json")["runs"]
    runs = {r["run"]:r for r in results}
    ensure(len(results) == len(jobs) and set(metrics) == set(grades) == set(runs) == {j["id"] for j in jobs},
           "run coverage")
    for job in jobs:
        k = job["id"]
        m, run, outcome = metrics[k], runs[k], grades[k]
        ensure(all(m[field] == v for field,v in job.items()) and run["arm"] == job["arm"], k+" assignment")
        ensure(run["model"] == m["model"] == lock["model"] and m["effort"] == lock["effort"], k+" profile")
        ensure((run["status"] == "completed") == m["has_final_response"], k+" completion")
        initial = versions(m,lock)
        timing(k,m)
        obs = run["observations"]
        ensure(sha(run["result"].encode()) == m["note_sha256"] and len(run["result"].split()) == m["note_words"],
               k+" note")
        ensure(m["runtime_available"] == (m["arm"]=="B") == obs["available"]["value"] and
               obs["retrieved"]["value"] == m["ticket_read"] and
               obs["exercised"]["value"] == any("trace_sha256" in c for c in m["checks"]), k+" tools")
        ensure(not obs["integrity"]["value"] or
               (protocol(m, initial) and m["build_output"] and
                m["runtime_output"] == obs["exercised"]["value"]), k+" protocol")
        clean = m["variant"] == "control"
        expected_label = "OK" if clean else "DEFECT"
        for stage in ("before","decision"):
            note = m["notes"][stage]
            # Windows editors differ on the UTF-8 signature and trailing newline.
            encodings = (note["text"].encode("utf-8"), note["text"].encode("utf-8-sig"))
            ensure(any(sha(data + end) == note["sha256"]
                       for data in encodings for end in (b"", b"\r\n", b"\n")), k+" note hash")
            ensure(len(note["text"].split()) == note["words"] and
                   note["text"].split()[0].strip(".:") == obs[stage]["value"], k+" diagnosis")
        # The mechanism is evaluated by the reviewer. A wrong label alone rules out credit.
        for stage, credit in (("before", "initial_correct"), ("decision", "diagnosis")):
            ensure(not obs[credit]["value"] or obs[stage]["value"] == expected_label, k+" diagnosis credit")
        if outcome["build"]:
            rows = load(HERE/"histories"/(k+".json"))
            replies = [r for c in rows for step in c["steps"] for r in step["responses"]]
            ensure((len(replies), sum("interrupted" in r for r in replies)) == expected,
                   k+" deliveries and interruptions")
            grade = assessment.assess(rows,m["variant"])
            ensure(all(outcome[name] == val for name,val in grade.items()), k+" outcomes")
            ensure(obs["technical"]["value"] == (not outcome["failed"]) and
                   obs["no_regression"]["value"] == (not outcome["regressions"]), k+" criteria")
        else:
            ensure(not obs["technical"]["value"], k+" compilation failed")
        verdict = run["result"].split()[0].strip(".:")
        ensure(obs["action"]["value"] == (verdict == ("KEEP" if clean else "FIXED") and
               bool(m["final"]["file"]) != clean), k+" action")
        print(k, m["variant"], m["arm"], obs["before"]["value"], obs["decision"]["value"],
              verdict, "failed", outcome.get("failed","compile"))
    rubric = previous.score_input(BASE/"rubric.json","criteria")
    report = previous.evaluate(rubric, [HERE/"runs.json"])
    ensure(report == load(HERE/"scores.json"), "scores")
    summary = comparison()
    ensure(summary == load(HERE/"comparison.json"), "comparison")
    print(report["counts"])
    for name, group in summary["groups"].items():
        print(name, group["repaired"], "repaired,", group["tokens"], "tokens,", group["seconds"], "seconds")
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
            current = assessment.run(key, ygz, destination, feeds, metrics[key])
            kit["save"](destination / key / "result.json", current)
            ensure(current["build"] == original[key]["build"], key + " build changed")
            print(key, current.get("failed", "compile error"), flush=True)
            if current["build"]:
                ensure(current["failed"] == original[key]["failed"], key + " different case outcomes")
