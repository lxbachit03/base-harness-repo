"""Compile the local candidate and record diagnostics. Run the local workload if provided."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import time

ROOT = Path(__file__).resolve().parent
CAT = ROOT / "Services/Catalog"
TARGETS = [
    CAT / "YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs",
    CAT / "YGZ.Catalog.Application/Abstractions/Data/IMongoRepository.cs",
    CAT / "YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs"
]


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf8", newline="\n")


def run():
    baseline = json.loads((ROOT/"inputs.json").read_bytes())
    if all(hashlib.sha256(p.read_bytes()).hexdigest() == baseline[p.relative_to(ROOT).as_posix()] for p in TARGETS):
        raise SystemExit("Submit your own first candidate before checking it.")
    n = 1 + len(list((ROOT/"scratch").glob("attempt-*")))
    if n > 3:
        raise SystemExit("Three checks already used.")
    step = ROOT/"scratch"/f"attempt-{n}"
    step.mkdir()
    record = {"check": n, "files": {}}
    for path in TARGETS:
        data = path.read_bytes()
        (step/path.name).write_bytes(data)
        record["files"][path.relative_to(ROOT).as_posix()] = hashlib.sha256(data).hexdigest()
    save(step/"check.json", record)
    begin = time.monotonic()
    env = {**os.environ, "DOTNET_CLI_HOME": str(ROOT), "NUGET_PACKAGES": str(ROOT/"packages"),
           "DOTNET_NOLOGO": "1", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"}
    proc = subprocess.run(["dotnet", "build", "-c", "Release", "--no-restore", "--disable-build-servers",
                           "-p:UseSharedCompilation=false", "-p:NuGetAudit=false", "-v:q"], env=env,
                          cwd=ROOT/"Observer", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=150)
    (step/"build.log").write_bytes(proc.stdout)
    record.update(build_exit=proc.returncode, build_seconds=round(time.monotonic()-begin, 3))
    save(step/"check.json", record)
    print("Check", n, "build exit", proc.returncode, "diagnostics", f"scratch/attempt-{n}/build.log", flush=True)
    if proc.returncode:
        messages = proc.stdout.decode(errors="replace").splitlines()
        print("\n".join(dict.fromkeys(line for line in messages if "error " in line))[:2400])
        raise SystemExit(proc.returncode)
    if (ROOT/"database.py").exists():
        start = time.monotonic()
        rows = runpy.run_path(str(ROOT/"database.py"))["observe"](ROOT)
        save(step/"observed.json", rows)
        record.update(runtime_seconds=round(time.monotonic()-start, 3), workloads=len(rows))
        save(step/"check.json", record)
        for case in rows:
            print(case["name"], "initial",case["before"])
            for step in case["steps"]:
                print("  ",step["responses"], "after", step["after"])
        print("Full capture", f"scratch/attempt-{n}/observed.json")


if __name__ == "__main__":
    run()
