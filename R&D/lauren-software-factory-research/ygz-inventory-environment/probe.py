"""Submit one local observation request and print its measured response."""
from pathlib import Path
import json
import time

root = Path(__file__).resolve().parent
scratch = root / "scratch"
if not (scratch / "before.txt").is_file():
    raise SystemExit("Initial assessment required.")
if (scratch / "decision.txt").exists():
    raise SystemExit("The decision is already final.")
print("Build verified", json.loads((root/"build.json").read_bytes())["compiler_exit"], flush=True)
if not (root/"runtime.enabled").is_file():
    print("Compilation evidence only. There are no runtime observations for this session.")
else:
    with (scratch/"request.txt").open("x") as request:
        request.write("observe")
    for _ in range(420):
        response = scratch / "readings.json"
        if response.is_file():
            print("Runtime observations", response.read_text(encoding="utf8"))
            break
        time.sleep(0.5)
    else:
        raise SystemExit("Observation unavailable. Report the gap.")
