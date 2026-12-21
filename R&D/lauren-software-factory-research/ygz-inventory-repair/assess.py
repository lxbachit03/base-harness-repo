"""Build an isolated submission and exercise it in two fresh MongoDB containers."""
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
api = runpy.run_path(str(HERE / "experiment.py"))
stock, app, check = api["STOCK"], api["app"], api["check"]
ensure, load, signature, sha = (api[n] for n in ("ensure", "load", "signature", "sha"))


def grade(data, fixture):
    rows = check["grade"](data, fixture)
    return dict(history=signature(data), workloads=len(rows), passed=sum(r["matches"] for r in rows),
                checks={k:all(r["checks"][k] for r in rows) for k in ("decisions", "sku", "model")},
                summary=check["summarize"](rows))


def apply_candidate(out, diff, submitted):
    # YGZ inputs use LF. Keep the exact byte comparison on Windows too.
    # This temporary Git override only affects the current grading process.
    prior = os.environ.get("GIT_CONFIG_COUNT")
    n = int(prior or 0)
    key, value = f"GIT_CONFIG_KEY_{n}", f"GIT_CONFIG_VALUE_{n}"
    os.environ.update({key: "core.autocrlf", value: "false", "GIT_CONFIG_COUNT": str(n+1)})
    try:
        api["apply"](out, diff, submitted)
    finally:
        del os.environ[key], os.environ[value]
        if prior is None:
            del os.environ["GIT_CONFIG_COUNT"]
        else:
            os.environ["GIT_CONFIG_COUNT"] = prior


def assess(key, source, out, feeds, meta):
    lock = load(HERE / "lock.json")
    fixture = load(HERE / "hidden.json")
    dest = out / key
    base = api["prepare"](source, dest, "pinned")
    ensure(signature(base) == lock["controls"]["pinned"]["files"], "YGZ inputs changed")
    diff = HERE / "patches" / (key + ".diff")
    ensure(sha(diff.read_bytes()) == meta["patch_sha256"], key + " patch changed")
    apply_candidate(dest, diff, meta["submitted"])
    for p, tag in base.items():
        if p not in api["ALLOWED"]:
            ensure(sha((dest/p).read_bytes()) == tag, key + " other file changed")
    # Use a separate process for each build to isolate NuGet paths and CLI state.
    try:
        deps = app["build"](dest, feeds)
    except subprocess.CalledProcessError:
        log = (dest / "build.log").read_text(encoding="utf8", errors="replace")
        if "error CS" not in log:
            raise
        return {"build":False, "trials":[]}
    ensure(deps == lock["controls"]["pinned"]["packages"], "package set changed")
    shutil.copyfile(stock / "probe.py.txt", dest / "probe.py")
    runs = []
    for n in range(1, 3):
        (dest / "scratch").mkdir()
        subprocess.run([sys.executable, "-I", "-B", "probe.py"], cwd=dest, check=True, timeout=230)
        trace = load(dest / "scratch/observed.json")
        (dest / "scratch").rename(dest / f"run-{n}")
        runs.append(grade(trace, fixture))
    return {"build":True, "trials":runs}
