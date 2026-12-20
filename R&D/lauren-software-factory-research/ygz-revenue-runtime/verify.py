"""Recheck saved evidence and scores. Optionally reproduce the native dashboard reports."""
import argparse
from datetime import datetime
import hashlib
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "ygz-checkout-trial"
api = runpy.run_path(str(HERE / "capture.py"))
load = api["load"]
sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
from replay_score import digest, evaluate, load as load_scores


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(value, message):
    if not value:
        raise ValueError(message)


def check_trace(data, variant, info):
    review = api["compare"](data, load(HERE / "Observer/scenarios.json"))
    require(review == load(HERE / (variant + "-grading.json")), variant + " changed results")
    failures = [k for k, row in review.items() if not row["matches"]]
    require(failures == info["mismatches"], variant + " mismatched queries")
    require(("FAIL" if failures else "PASS") == info["verdict"], "classification")
    require(digest(data) == info["trace"], variant + " trace changed")


def followup():
    """Supplemental query, kept out of all 16 original observations and their scores."""
    saved = load(HERE / "clock-followup.json")
    fixture = load(HERE / "Observer/scenarios.json")
    fixture["queries"] = [saved["query"]]
    require(saved["query"] == dict(id="lower-clock", tenant="north",
            start="2025-05-01T14:20:00Z", end="2025-05-01T14:20:00Z"), "follow-up request")
    for variant in ("pinned", "adjusted"):
        require(api["compare"](saved[variant], fixture)["lower-clock"]["matches"],
                variant + " lower limit")
    return fixture, saved


def check_usage(usage, key):
    require(usage["input_tokens"] + usage["output_tokens"] == usage["total_tokens"] and
            0 <= usage["cached_input_tokens"] <= usage["input_tokens"] and
            usage["total_tokens"] - usage["cached_input_tokens"] == usage["uncached_input_plus_output"],
            key + " token accounting")


def report_costs(metrics):
    writes = load(HERE / "submission-usage.json")
    tools = load(HERE / "tool-output.json")
    require(set(writes) == set(metrics) == set(tools), "measurement coverage")
    for key, m in metrics.items():
        check_usage(m["tokens"], key)
        start, submit, end = (datetime.fromisoformat(m[label + "_utc"])
                              for label in ("session", "submitted", "completed"))
        require(round((submit - start).total_seconds(), 3) == m["session_to_review_s"] and
                0 <= m["session_to_review_s"] <= 360, key + " submission time")
        require(len(writes[key]) == m["review_writes"] and writes[key], key + " writes")
        require(len(tools[key]["driver_start_end_s"]) == len(m["probe_seconds"]), key + " driver calls")
        last, total = submit, 0
        for entry in writes[key]:
            check_usage(entry["tokens"], key)
            command = datetime.fromisoformat(entry["command_completed_utc"])
            stamp = datetime.fromisoformat(entry["usage_utc"])
            require(last <= command <= stamp <= end, key + " event order")
            require(total <= entry["tokens"]["total_tokens"] <= m["tokens"]["total_tokens"], key + " usage order")
            last, total = stamp, entry["tokens"]["total_tokens"]
    for arm in ("A", "B"):
        ids = [k for k, m in metrics.items() if m["arm"] == arm]
        print(arm, "mean seconds to first submission",
              round(sum(metrics[k]["session_to_review_s"] for k in ids) / len(ids), 3))
        for label, group in (("full session", metrics), ("first write", {k: writes[k][0] for k in ids})):
            print(arm, label, "total", sum(group[k]["tokens"]["total_tokens"] for k in ids),
                  "uncached plus output", sum(group[k]["tokens"]["uncached_input_plus_output"] for k in ids))


def audit():
    lock = load(HERE / "lock.json")
    require(sha(HERE / "lock.json") == "413ea86836a1b41eea4b73cb12ed55c555aaf0ebe194b42332a804a183c41748", "initial lock")
    require(sha(HERE / "recovery.json") == "c1e99f3a2eeec62e14c9a8a4c5f524b495ff7966c738a36df3e3a06451749a46", "recovery lock")
    require(lock["ygz"] == api["PIN"], "wrong YGZ pin")
    require(sha(PRIOR / "probe.py.txt") == lock["driver"], "driver")
    for name, fingerprint in {**lock["trial"], "draw.json": lock["assignment_sha256"]}.items():
        require(sha(HERE / name) == fingerprint, name)
    prompt = (HERE / "protocol.md").read_text(encoding="utf8").split("~~~text\n")[1].split("\n~~~")[0]
    require(api["sha"](prompt.encode()) == lock["worker_prompt_sha256"], "prompt")
    metrics = load(HERE / "metrics.json")
    repair = load(HERE / "recovery.json")
    require(repair["original"] == lock["driver"] and sha(HERE / "probe.py.txt") == repair["corrected"],
            "driver versions")
    require(sha(HERE / "launcher-recovery.md") == repair["recovery"], "recovery decision")
    initial = {d["id"]: d for d in load(HERE / "draw.json")}
    jobs = {d["id"]: d for d in repair["draw"]}
    require(len(jobs) == 4 and set(jobs) == set(metrics) == set(repair["tree_sha256"]), "attempts")
    for key, job in jobs.items():
        old = repair["fresh"].get(key, key)
        require(job == dict(initial[old], id=key), "changed assignment")
    diagnostic = load(HERE / "interrupted-pair.json")
    require(set(diagnostic) == set(repair["fresh"].values()), "interrupted reviews")
    for key, entry in diagnostic.items():
        require(entry["metrics"]["tree_after"] == lock["tree_sha256"][key], key + " original inputs")
        if initial[key]["arm"] == "B":
            variant = initial[key]["patch"]
            check_trace(load(HERE / "traces" / (key + ".json")), variant, lock["preflight"][variant])
    for variant, info in lock["preflight"].items():
        require({j["arm"] for j in jobs.values() if j["patch"] == variant} == {"A", "B"}, variant)
        check_trace(load(HERE / "traces" / (variant + ".json")), variant, info)
    runs = load(HERE / "runs.json")["runs"]
    require(len(runs) == len(jobs) and {r["run"] for r in runs} == set(jobs), "scored attempts")
    for run in runs:
        key = run["run"]
        job, m = jobs[key], metrics[key]
        variant = job["patch"]
        info = lock["preflight"][variant]
        runtime = job["arm"] == "B"
        require(all(m[k] == v for k, v in job.items()) and run["arm"] == job["arm"], key + " assignment")
        require(m["tree_after"] == repair["tree_sha256"][key] and m["source"] == info["source"], key + " source")
        require(m["runtime_available"] == runtime and
                m["assembly"] == (info["assembly"] if runtime else None), key + " access")
        for field, value in (("available", runtime), ("retrieved", m["ticket_read"]),
                             ("exercised", bool(m["probe_seconds"]))):
            require(run["observations"][field]["value"] == value, key + " " + field)
        trace = HERE / "traces" / (key + ".json")
        if trace.exists():
            require(runtime and m["trace_sha256"] == info["trace"], key + " capture")
            check_trace(load(trace), variant, info)
        if run["status"] == "completed":
            require(trace.exists() == runtime and len(m["probe_seconds"]) == int(runtime), key + " execution")
            expected = "PASS" if info["verdict"] == "PASS" else "FAIL"
            require(run["result"].startswith(expected) == run["observations"]["classification"]["value"],
                    key + " classification")
            require(len(run["result"].split()) == m["review_words"], key + " submission length")
            if m["review_writes"] != 1:
                require(not run["observations"]["integrity"]["value"], key + " submission count")
    followup()
    report_costs(metrics)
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
        source = args.ygz.resolve(strict=True)
        feeds = [d.resolve(strict=True) for d in args.feed]
        if out.is_relative_to(HERE.parents[2]) or out.is_relative_to(source) or out.exists():
            parser.error("Supply a fresh directory outside both repositories.")
        if not all(d.is_dir() for d in feeds):
            parser.error("Use a local NuGet folder.")
        out.mkdir(parents=True)
        fixture, saved = followup()
        for variant, info in frozen["preflight"].items():
            directory = out / variant
            inputs = api["prepare"](source, directory, variant)
            require(digest(inputs) == info["inputs"], variant + " inputs changed")
            require(api["build"](directory, feeds) == info["packages"], "package set changed")
            shutil.copyfile(HERE / "probe.py.txt", directory / "probe.py")
            (directory / "scratch").mkdir()
            subprocess.run([sys.executable, "-I", "-B", "probe.py"], cwd=directory, check=True, timeout=240)
            data = load(directory / "scratch/observed.json")
            check_trace(data, variant, info)
            print(variant, info["verdict"], "discrepancies", info["mismatches"], flush=True)
            extra = out / ("clock-" + variant)
            shutil.copytree(directory / "Observer", extra / "Observer")
            api["save"](extra / "Observer/scenarios.json", fixture)
            require(api["observe"](extra) == saved[variant], variant + " follow-up changed")
        print("Both YGZ builds match the original observations.")
