"""Rebuild isolated patches and compare checked versus submitted code on fresh databases."""
from pathlib import Path
import runpy
import subprocess
import re

HERE = Path(__file__).resolve().parent
lab = runpy.run_path(str(HERE / "lab.py"))
judge = runpy.run_path(str(HERE / "grade.py"))
load, save, ensure, sha, signature = (lab[n] for n in ("load", "save", "ensure", "sha", "signature"))
GROUPS = {"redelivery": {"serial", "no-reply"},
          "recovery": {"between-room", "between-last", "after-model", "first-write", "repeated-stop"},
          "concurrency": {"same-last", "two-skus", "contend", "restart-race"}}


def evaluate(rows):
    details = judge["grade"](rows, load(HERE / "hidden.json"))
    cases = {r["name"]:r["passed"] for r in details}
    ensure(set(cases) == set.union(*GROUPS.values()), "case grouping")
    return dict(history=signature(rows), passed=sum(cases.values()),
                criteria={k:all(cases[n] for n in v) for k,v in GROUPS.items()}, cases=details)


def apply_patch(dest, info):
    path = HERE / "patches" / info["file"]
    ensure(sha(path.read_bytes()) == info["sha256"], "diff changed")
    targets = {line[6:] for line in path.read_text(encoding="utf8").splitlines() if line.startswith("+++ b/")}
    ensure(targets and targets <= set(lab["ALLOWED"]), "patch scope")
    subprocess.run(["git", "-c", "core.autocrlf=false", "apply", "--whitespace=nowarn", str(path)],
                   cwd=dest, check=True, timeout=25)
    ensure(lab["source_hash"](dest) == info["files"], "unexpected applied patch")
    repo = (dest / lab["app"]["REPO"]).read_text(encoding="utf8")
    ensure(repo.count(lab["CLIENT"]) == 1, "client instrumentation changed")


def build(source, dest, meta, feeds):
    frozen = load(HERE / "lock.json")
    inputs = lab["prepare"](source, dest, hidden=True)
    ensure(signature(inputs) == frozen["hidden_files"], "hidden inputs changed")
    apply_patch(dest, meta)
    for name, tag in inputs.items():
        if name not in lab["ALLOWED"]:
            ensure(sha((dest / name).read_bytes()) == tag, name)
    try:
        deps = lab["build"](dest, feeds)
    except subprocess.CalledProcessError:
        text = (dest / "build.log").read_text(encoding="utf8", errors="replace")
        errors = sorted(set(re.findall(r"error (CS\d+):", text)))
        if not errors:
            raise
        return errors
    ensure(deps == frozen["dependencies"], "packages changed")
    return []


def run(key, source, out, feeds, item):
    result = {}
    for stage, version in [("first", item["checks"][0]["patch"]), ("final", item["final"])]:
        if stage == "first" or version["files"] != item["checks"][0]["patch"]["files"]:
            dest = out / key / stage
            errors = build(source, dest, version, feeds)
        record = {"build": not errors, "errors": errors, "patch":version["file"]}
        if not errors:
            data = lab["observe"](dest)
            save(out / key / (stage + ".json"), data)
            record.update(evaluate(data))
        result[stage] = record
        save(out / key / "assessment.json", result)
        print(key, stage, errors or record["passed"], flush=True)
    return result
