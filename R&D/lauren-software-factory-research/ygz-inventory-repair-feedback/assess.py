"""Replay the final submitted code on fresh, previously withheld YGZ workloads."""
from pathlib import Path
import runpy
import re
import subprocess

HERE = Path(__file__).resolve().parent
kit = runpy.run_path(str(HERE/"study.py"))
ensure, load, sha, signature = (kit[k] for k in ("ensure","load","sha","signature"))


def assess(history, variant):
    cases = kit["grade"](history, True)
    require_cases = [r["name"] for r in cases]
    ensure(len(set(require_cases)) == len(cases) == 15, "incomplete cases")
    failures = [r["name"] for r in cases if not r["passed"]]
    original = load(HERE/"lock.json")["controls"][variant]["hidden"]["failed"]
    return dict(history=signature(history), failed=failures,
                regressions=sorted(set(failures)-set(original)),
                fixed=sorted(set(original)-set(failures)), cases=cases)


def run(key, source, out, feeds, m):
    d = out / key
    initial = load(HERE/"lock.json")["controls"][m["variant"]]
    files = kit["prepare"](source, d, m["variant"], hidden=False)
    ensure(signature(files) == initial["inputs"], "input drift")
    meta = m["final"]
    if meta["file"]:
        diff = HERE/"patches"/meta["file"]
        ensure(sha(diff.read_bytes()) == meta["sha256"], "edited diff")
        targets = {line[6:] for line in diff.read_text(encoding="utf8").splitlines() if line.startswith("+++ b/")}
        ensure(targets and targets <= set(kit["ALLOWED"]), "unexpected path")
        subprocess.run(["git","-c","core.autocrlf=false","apply","--whitespace=nowarn",str(diff)],
                       cwd=d, check=True, timeout=25)
    ensure(kit["kit"]["source_hash"](d) == meta["files"], "final source")
    for name, tag in files.items():
        if name not in kit["ALLOWED"]:
            ensure(sha((d/name).read_bytes()) == tag, name)
    (d/"Observer/scenarios.json").write_bytes((HERE/"hidden.json").read_bytes())
    try:
        deps = kit["kit"]["build"](d, feeds)
    except subprocess.CalledProcessError:
        errors = sorted(set(re.findall(r"error (CS\d+):", (d/"build.log").read_text(errors="replace"))))
        if not errors:
            raise
        return {"build":False, "errors":errors}
    ensure(deps == initial["packages"], "dependency change")
    data, _ = kit["evaluate"](d,True)
    kit["save"](d/"observed.json",data)
    return dict(build=True, **assess(data, m["variant"]))
