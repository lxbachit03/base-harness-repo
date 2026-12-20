"""Recheck saved evidence and scores. Optionally reproduce the native Checkout traces."""
import argparse
import hashlib
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "ygz-checkout-trial"
api = runpy.run_path(str(PRIOR / "replay.py"))
load, require = api["load"], api["require"]
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import digest, evaluate, load as load_scores


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_trace(data, variant, info):
    result = api["grade"](data, variant, load(PRIOR / "traces/reference.json"))
    require(result == info["verdict"], variant + " oracle changed")
    require(digest(api["normalize"](data)) == info["trace"], variant + " trace changed")


def audit():
    lock = load(HERE / "lock.json")
    require(sha(PRIOR / "lock.json") == lock["prior_lock_sha256"], "prior baseline")
    require(sha(PRIOR / "probe.py.txt") == lock["driver"], "driver")
    for name, fingerprint in {**lock["trial"], "draw.json": lock["assignment_sha256"]}.items():
        require(sha(HERE / name) == fingerprint, name)
    metrics = load(HERE / "metrics.json")
    jobs = {d["id"]: d for d in load(HERE / "draw.json")}
    require(len(jobs) == 4 and set(jobs) == set(metrics) == set(lock["tree_sha256"]), "attempts")
    for variant, info in lock["preflight"].items():
        require({j["arm"] for j in jobs.values() if j["patch"] == variant} == {"A", "B"}, variant)
        check_trace(load(HERE / "traces" / (variant + ".json")), variant, info)
    runs = load(HERE / "runs.json")["runs"]
    require({r["run"] for r in runs} == set(jobs), "scored attempts")
    for run in runs:
        key = run["run"]
        job, m = jobs[key], metrics[key]
        variant = job["patch"]
        info = lock["preflight"][variant]
        runtime = job["arm"] == "B"
        require(all(m[k] == v for k, v in job.items()) and run["arm"] == job["arm"], key + " assignment")
        require(m["tree_after"] == lock["tree_sha256"][key] and m["source"] == info["source"], key + " source")
        require(m["runtime_available"] == runtime and
                m["assembly"] == (info["assembly"] if runtime else None), key + " access")
        trace = HERE / "traces" / (key + ".json")
        if trace.exists():
            require(runtime and m["trace_sha256"] == info["trace"], key + " capture")
            check_trace(load(trace), variant, info)
        if run["status"] == "completed":
            require(trace.exists() == runtime and len(m["probe_seconds"]) == int(runtime), key + " execution")
            expected = "PASS" if info["verdict"] == "PASS" else "FAIL"
            require(run["result"].startswith(expected) == run["observations"]["classification"]["value"],
                    key + " classification")
        usage = m["tokens"]
        if usage:
            require(usage["input_tokens"] + usage["output_tokens"] == usage["total_tokens"] and
                    usage["total_tokens"] - usage["cached_input_tokens"] == usage["uncached_input_plus_output"],
                    key + " token accounting")
    score = evaluate(load_scores(HERE / "rubric.json", "criteria"), [HERE / "runs.json"])
    require(score == load(HERE / "scores.json"), "scores changed")
    print("Reviewer scores", score["counts"], flush=True)
    return lock


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path, action="append")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    frozen = audit()
    if any((args.ygz, args.feed, args.out)):
        if not all((args.ygz, args.feed, args.out)):
            parser.error("Use --ygz, --feed and --out together for a native rerun.")
        out = args.out.resolve()
        api["replay"](args.ygz.resolve(strict=True), [d.resolve(strict=True) for d in args.feed], out)
        for name, item in frozen["preflight"].items():
            check_trace(load(out / name / "trace.json"), name, item)
        print("Both native variants match the frozen comparison.")
