"""Recompile the recorded YGZ slice and independently check saved observations.

Use a fresh output directory and a local NuGet source. This does not invoke
an agent, mutate the YGZ checkout, or use a solver.
"""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "formal-methods-skills-research/research_notes/ygz-agent-comparison"
sys.path.insert(0, str(OLD))
from replay import canonical, check_lock, read, require
from score import assess, grade
from source import PIN, TARGET, apply, digest, extract
from trial import observe, save


def replay(ygz, feed, out):
    lock = read(HERE / "lock.json")
    require(lock["ygz"] == PIN and digest((OLD / "lock.json").read_bytes()) == lock["phase12_lock"], "pin")
    for name, sha in {**lock["trial"], "draw.json": lock["assignment_sha256"],
                      "preflight.json": lock["preflight_sha256"]}.items():
        require(digest((HERE / name).read_bytes()) == sha, name)

    out.mkdir(parents=True, exist_ok=False)
    corpus = check_lock(out)
    draw = read(HERE / "draw.json")
    batches = read(HERE / "batches.json")
    public = read(HERE / "public.json")
    require(public == read(OLD / "public.json"), "public examples")
    require(all(b[0]["cases"] == public for b in batches.values()), "public observations")
    metrics = read(HERE / "metrics.json")
    files = {"control": read(OLD / "evidence/control.json"),
             "M-final": read(OLD / "evidence/receipts.json")["M"]["final"]}
    expected_scores = read(HERE / "preflight.json")
    source = out / "source"
    extract(ygz, source)
    initial = (source / TARGET).read_bytes()
    inputs = [case for _, case in corpus]
    extras = [case for row in draw for batch in batches[row["id"]] for case in batch["cases"]]
    review = {row["id"]: {} for row in draw}

    for label in ("baseline", "control", "M-final"):
        (source / TARGET).write_bytes(initial)
        if label in files:
            apply(source, OLD / "evidence" / files[label]["patch"])
            require(digest((source / TARGET).read_bytes()) == files[label]["lf_sha256"], label)
        rows = observe(source, out / "build", str(feed), inputs + extras)
        if label == "baseline":
            base = rows
            libs = read(out / "build/Shared/obj/project.assets.json")["libraries"]
            deps = {name: values["sha512"] for name, values in libs.items()}
            require(digest(canonical(deps)) == read(OLD / "evidence/environment.json")["dependency_hash"],
                    "Shared dependencies")
        actual = rows[:len(inputs)]
        result = grade(corpus, actual, base[:len(inputs)])
        result["capture_sha256"] = digest(canonical(actual))
        require(result == read(OLD / "evidence/results.json")["scores"][label], label + " original score")
        del result["witnesses"]
        require(result == expected_scores[label], label + " preflight")
        print(label, result["passed"], "/", result["total"], flush=True)
        if label == "baseline":
            continue

        offset = len(inputs)
        for entry in draw:
            key = entry["id"]
            failures = {}
            require(0 < len(batches[key]) <= 3, key + " batch count")
            for batch in batches[key]:
                cases = batch["cases"]
                require(0 < len(cases) <= 100, key + " case count")
                end = offset + len(cases)
                native = rows[offset:end]
                if entry["patch"] == label:
                    require(batch["source"] == files[label]["lf_sha256"] == metrics[key]["source"], key + " input")
                    require(native == batch["result"], key + " C# output")
                issues = [assess(case, got, old) for case, got, old
                          in zip(cases, native, base[offset:end], strict=True)]
                failures[batch["file"]] = {str(i): problems for i, problems in enumerate(issues) if problems}
                offset = end
            require(metrics[key]["tree_after"] == lock["tree_sha256"][key], key + " file inventory")
            review[key][label] = failures
        require(offset == len(rows), "observation count")

    save(out / "comparison.json", review)
    require(review == read(HERE / "comparison.json"), "cross-patch observations")
    print("Matched all saved C# observations.", len(extras), "inputs per implementation, including repeats.")

    sys.path.insert(0, str(HERE.parents[2] / ".agents/skills/improve-harness/scripts"))
    from replay_score import evaluate, load

    scores = evaluate(load(HERE / "rubric.json", "criteria"), [HERE / "runs.json"])
    require(scores == read(HERE / "scores.json"), "offline reviewer score")
    runs = {r["run"]: r for r in read(HERE / "runs.json")["runs"]}
    for row in draw:
        key = row["id"]
        require(runs[key]["arm"] == row["arm"], key + " assignment")
        expected = "PASS" if expected_scores[row["patch"]]["passed"] == len(corpus) else "FAIL"
        correct = runs[key]["result"].split()[0] == expected
        require(correct == runs[key]["observations"]["correct_verdict"]["value"], key + " verdict")
    print("Matched decisions and offline rubric scores.", scores["counts"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("ygz", "feed", "out"):
        parser.add_argument("--" + name, required=True, type=Path)
    args = parser.parse_args()
    replay(args.ygz.resolve(strict=True), args.feed.resolve(strict=True), args.out.resolve())
