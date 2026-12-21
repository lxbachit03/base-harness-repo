"""Validate the repeated medium trial and optionally rebuild the submitted YGZ versions."""
import argparse
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIRST = HERE.parent / "ygz-inventory-feedback-medium"
LOCK = "d58f1de2a03282222a318b32b3ccee771840762fc28b9f743eaf250ccdb602f5"


def verifier():
    spec = spec_from_file_location("medium_trial", FIRST / "verify.py")
    instance = module_from_spec(spec)
    spec.loader.exec_module(instance)
    return instance


# Keep the baseline's module state untouched. Reuse its grading, timing
# and evidence checks, binding only the repeat's paths and lock.
history = verifier()
repeat = verifier()
repeat.HERE = repeat.artifacts.HERE = repeat.assessment.HERE = HERE
repeat.LOCK = LOCK
assessment, protocol = repeat.assessment, repeat.protocol
load, ensure, sha = repeat.load, repeat.ensure, repeat.sha


def frozen():
    lock, jobs = repeat.frozen()
    for path, tag in lock["medium_files"].items():
        ensure(sha((FIRST / path).read_bytes()) == tag, "first medium run " + path)
    saved, earlier = history.frozen()
    ensure(saved["model"] == lock["model"] and saved["effort"] == lock["effort"], "medium profile")
    for job, old in zip(jobs, earlier, strict=True):
        new_key, old_key = job["id"], old["id"]
        ensure(lock["previous_medium"][new_key] == old_key and job == dict(old, id=new_key),
               "first medium assignment " + new_key)
        ensure(lock["worker_sources"][new_key] == saved["worker_sources"][old_key]
               and lock["matched_to"][new_key] == saved["matched_to"][old_key], "input " + new_key)
    return lock, jobs


def paired_costs(first, second):
    """Match by wave. Include every session in each trial's main comparison."""
    totals = {"A": {}, "B": {}}
    pairs = []
    for study, metrics in (("221", first), ("222", second)):
        for wave in range(1, 6):
            a, b = [next(m for m in metrics.values() if m["wave"] == wave and m["arm"] == arm)
                    for arm in "AB"]
            ensure(a["variant"] == b["variant"], "unmatched arms")
            left, right = repeat.measures(a), repeat.measures(b)
            pairs.append(dict(study=study, variant=a["variant"], A=a["id"], B=b["id"],
                              delta={k: round(right[k] - left[k], 5) for k in left}))
            for m, values in ((a, left), (b, right)):
                arm = totals[m["arm"]]
                for k in ("tokens", "uncached", "full", "uncached_full", "seconds"):
                    arm[k] = arm.get(k, 0) + values[k]
    for arm in totals.values():
        arm["mean_seconds"] = round(arm.pop("seconds") / len(pairs), 5)
    return dict(pooled_medium=totals, B_minus_A=pairs)


def comparison():
    lock, jobs = frozen()
    studies = {"220": (repeat.BASE, "max"), "221": (FIRST, "medium"), "222": (HERE, "medium")}
    groups = {study + "_" + arm: repeat.summarize(folder, effort, arm)
              for study, (folder, effort) in studies.items() for arm in "AB"}
    metrics = {study: load(folder / "metrics.json") for study, (folder, _) in studies.items()}
    pairs = []
    for job in jobs:
        key = job["id"]
        new = metrics["222"][key]
        current = repeat.measures(new)
        row = dict(variant=job["variant"], arm=job["arm"], wave=job["wave"], run=key)
        for study, field in (("220", "matched_to"), ("221", "previous_medium")):
            other = lock[field][key]
            prior = metrics[study][other]
            ensure(all(prior[f] == new[f] for f in ("arm", "wave", "variant", "restored_tree")),
                   "different starting conditions " + key)
            earlier = repeat.measures(prior)
            row[study] = dict(run=other, identical_submission=prior["submitted"] == new["submitted"],
                              delta={k: round(v - earlier[k], 5) for k, v in current.items()})
        pairs.append(row)
    return dict(groups=groups, pairs=pairs, **paired_costs(metrics["221"], metrics["222"]))


def audit():
    frozen()
    with redirect_stdout(StringIO()):
        history.audit()
    # #221's audit compares the computed summary with comparison.json.
    # Use the three-study summary here. Its per-session rules stay unchanged.
    repeat.comparison = comparison
    return repeat.audit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ygz", type=Path)
    parser.add_argument("--feed", type=Path, action="append")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--run", help="replay only one #222 submission")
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
