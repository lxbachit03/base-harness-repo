"""Check the frozen inventory review and optionally build and replay both MongoDB workloads."""
import argparse
from datetime import datetime
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
app = runpy.run_path(str(HERE / "capture.py"))
judge = runpy.run_path(str(HERE / "grade.py"))
require, grade, summarize = (judge[k] for k in ("require", "grade", "summarize"))
sha, signature, load = (app[k] for k in ("sha", "signature", "load"))
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import evaluate, load as load_score

LOCK = "afd48afcaa4ea9a399c6b0b685eed182df434541b7cdb5f1937abeb7e123d272"


def check_history(trace, fixture, version, expected):
    rows = grade(trace, fixture)
    verdict = "PASS" if all(r["matches"] for r in rows) else "FAIL"
    require(verdict == expected, version + " unexpected verdict")
    summary = summarize(rows)
    require(summary["control"]["passed"] == 1, version + " serial control")
    for name in ("one-left", "enough", "mixed", "siblings"):
        require(summary[name]["passed"] == (3 if version == "guarded" else 0),
                name + " aligned outcomes changed")
    return rows


def frozen():
    require(sha((HERE / "lock.json").read_bytes()) == LOCK, "study inputs changed")
    lock = load(HERE / "lock.json")
    require(lock["ygz"] == app["PIN"], "pinned YGZ commit")
    for name, tag in lock["trial"].items():
        require(sha((HERE / name).read_bytes()) == tag, name)
    question = (HERE / "protocol.md").read_text(encoding="utf8").split("~~~text\n")[1].split("\n~~~")[0]
    require(sha(question.encode()) == lock["worker_prompt_sha256"], "prompt")
    fixture = load(HERE / "Observer/scenarios.json")
    for version, spec in lock["preflight"].items():
        data = load(HERE / "traces" / (version + ".json"))
        require(signature(data) == spec["trace"], version + " preflight trace")
        rows = check_history(data, fixture, version, spec["verdict"])
        require(summarize(rows) == spec["summary"] and rows == load(HERE / (version + "-grading.json")),
                version + " preflight assessment")
    return lock, fixture


def replay(lock, fixture, args):
    out = args.out.resolve()
    source = args.ygz.resolve(strict=True)
    feeds = [f.resolve(strict=True) for f in args.feed]
    require(not out.exists() and not out.is_relative_to(HERE.parents[2]) and
            not out.is_relative_to(source), "choose a new directory outside both repositories")
    require(all(f.is_dir() for f in feeds), "expected local NuGet folders")
    out.mkdir(parents=True)
    for version, info in lock["preflight"].items():
        dest = out / version
        files = app["prepare"](source, dest, version)
        require(signature(files) == info["inputs"], version + " source drift")
        require(app["build"](dest, feeds) == info["packages"], version + " packages changed")
        shutil.copyfile(HERE / "probe.py.txt", dest / "probe.py")
        (dest / "scratch").mkdir()
        subprocess.run([sys.executable, "-I", "-B", "probe.py"], cwd=dest, check=True, timeout=240)
        data = load(dest / "scratch/observed.json")
        rows = check_history(data, fixture, version, info["verdict"])
        app["save"](dest / "grading.json", rows)
        print(version, info["verdict"], summarize(rows), flush=True)

def costs(metrics):
    for name in ("A", "B"):
        group = [m for m in metrics.values() if m["arm"] == name]
        print(name, "sessions", len(group), flush=True)
        for when in ("full", "first"):
            if when == "full" and any(not m["full_usage_available"] for m in group):
                print("full session total unavailable, last recorded counters follow")
                when = "last recorded"
            values = [m["tokens"] if when != "first" else m["first_usage"]["tokens"] for m in group]
            print(when, "total", sum(u["total_tokens"] for u in values), "uncached plus output",
                  sum(u["uncached_input_plus_output"] for u in values))
        for label in ("session_to_review_s", "wave_to_review_s"):
            print(label, round(sum(m[label] for m in group) / len(group), 3))


def check_time(m):
    start, submit, end = [datetime.fromisoformat(m[k + "_utc"]) for k in ("session", "submitted", "completed")]
    stamp = datetime.fromisoformat(m["first_usage"]["utc"])
    require(start <= submit <= stamp <= end and
            round((submit - start).total_seconds(), 3) == m["session_to_review_s"], "time to decision")
    require(round((submit - datetime.fromisoformat(m["wave_utc"])).total_seconds(), 3)
            == m["wave_to_review_s"], "time from dispatch")
    require(m["review_writes"] == len(m["write_events"]) and
            submit <= datetime.fromisoformat(m["write_events"][0]) <= stamp, "submission event")
    for usage in [m["tokens"], m["first_usage"]["tokens"]]:
        require(usage["input_tokens"] + usage["output_tokens"] == usage["total_tokens"] and
                0 <= usage["cached_input_tokens"] <= usage["input_tokens"] and
                usage["total_tokens"] - usage["cached_input_tokens"] == usage["uncached_input_plus_output"],
                "token accounting")
    require(m["first_usage"]["tokens"]["total_tokens"] <= m["tokens"]["total_tokens"], "usage order")

def audit(lock, fixture):
    draw = load(HERE / "draw.json")
    jobs = {j["id"]: j for j in draw}
    metrics = load(HERE / "metrics.json")
    runs = load(HERE / "runs.json")["runs"]
    require(len(runs) == len(draw) == len(jobs) == 8, "attempt count")
    require(set(jobs) == set(metrics) == set(lock["tree_sha256"]) == {r["run"] for r in runs}, "allocation")
    for n in range(1, 5):
        pair = [j for j in draw if j["wave"] == n]
        require(len(pair) == 2 and {p["arm"] for p in pair} == {"A", "B"} and
                len({j["patch"] for j in pair}) == 1, "pair " + str(n))
    for run in runs:
        key = run["run"]
        job, m = jobs[key], metrics[key]
        version = m["patch"]
        spec = lock["preflight"][version]
        uses = m["arm"] == "B"
        require(all(m[k] == v for k, v in job.items()) and run["arm"] == job["arm"], key + " assignment")
        require(m["tree_after"] == lock["tree_sha256"][key] and m["source"] == spec["source"], key + " inputs")
        for field in ("assembly", "collector"):
            require(m[field] == (spec[field] if uses else None), key + " " + field)
        trace = HERE / "traces" / (key + ".json")
        require(uses == m["runtime_available"] == bool(m["probe_seconds"]) == trace.exists(),
                key + " runtime exposure")
        if uses:
            data = load(trace)
            require(signature(data) == m["trace_sha256"] and m["capture_grade"] == spec["verdict"], key + " data")
            rows = check_history(data, fixture, version, spec["verdict"])
            require(summarize(rows) == m["summary"], key + " summary")
        check_time(m)
        reply = run["result"]
        require(len(reply.split()) == m["review_words"] and sha(reply.encode()) == m["review_sha256"],
                key + " submission")
        observations = run["observations"]
        for label, observed in (("classification", reply.split()[0] == spec["verdict"]), ("available", uses),
                                ("retrieved", m["ticket_read"]), ("exercised", bool(m["probe_seconds"]))):
            require(observations[label]["value"] == observed, key + " " + label)
        if observations["integrity"]["value"]:
            require(m["session_to_review_s"] <= 360 and m["review_words"] <= 300 and m["review_writes"] == 1 and
                    m["all_workdirs_match"] and m["ticket_read"] and m["session_check_read"] and
                    len(m["probe_seconds"]) == int(uses) and m["trace_read"] == uses, key + " protocol")
    scores = evaluate(load_score(HERE / "rubric.json", "criteria"), [HERE / "runs.json"])
    require(scores == load(HERE / "scores.json"), "review scoring")
    print("Review sessions", scores["counts"])
    costs(metrics)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path, action="append")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    lock, fixture = frozen()
    audit(lock, fixture)
    if any((args.ygz, args.feed, args.out)):
        if not all((args.ygz, args.feed, args.out)):
            parser.error("Use --ygz, --feed and --out together for a native replay.")
        replay(lock, fixture, args)
