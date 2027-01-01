"""Recalculate the saved totals without model access or external packages."""
import csv
from pathlib import Path
from statistics import median

with Path(__file__).with_name("runs.csv").open(encoding="utf-8-sig") as stream:
    rows = list(csv.DictReader(stream))
assert len({(r["run"], r["task"]) for r in rows}) == len(rows) == 38
for r in rows:
    assert sum(int(r[k]) for k in ("prompt_source", "answer", "verification")) == int(r["core"])
    assert int(r["core"]) + int(r["guidance"]) == int(r["total"])

for arm in "ASCHD":
    data = [r for r in rows if r["run"].startswith(arm)]
    for i in "12":
        tasks = sorted(r["task"] for r in data if r["run"] == arm+i)
        assert tasks == list("RV" if arm+i == "D2" else "BFRV")
    if arm == "D":
        print("D sensitivity only, six completed")
        continue
    print(arm, "median total, core, seconds", *(
        median(float(r[k]) for r in data) for k in ("total", "core", "seconds")))
    print("B F R V", *(median(int(r["total"]) for r in data if r["task"] == task)
                          for task in "BFRV"))
    print("blocks", *(sum(int(r["total"]) for r in data if r["run"] == arm+i)
                      for i in "12"))
