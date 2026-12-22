"""Summarize verified UI trials without driving the desktop."""
import argparse
import csv
from statistics import mean, median

TOOLS = ("agent-desktop", "codex-computer-use")


def read_runs(path):
    runs = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        for row in reader:
            try:
                tool, task = row["tool"], row["task"].strip()
                key = (task, int(row["trial"]), tool)
                status = row["status"]
                if tool not in TOOLS or not task or key[1] < 1 or key in runs:
                    raise ValueError("invalid or duplicate trial")
                if status not in ("ok", "wrong", "error") or not row["expected"]:
                    raise ValueError("invalid status or missing expectation")
                if status != "error" and (not row["observed"] or
                        (row["expected"] == row["observed"]) != (status == "ok")):
                    raise ValueError("observation and status disagree")
                for field in ("elapsed_ms", "text_tokens", "image_tokens", "images"):
                    row[field] = int(row[field]) if row[field] else None
                    if row[field] is not None and row[field] < 0:
                        raise ValueError("negative measurement")
                if status != "error" and row["elapsed_ms"] is None:
                    raise ValueError("missing duration")
                runs[key] = row
            except (KeyError, TypeError, ValueError) as exc:
                raise SystemExit(f"{path} line {reader.line_num}: {exc}") from exc
    if not runs:
        raise SystemExit("No trials recorded")
    return runs


def summarize(runs):
    for task in sorted({key[0] for key in runs}):
        print(task)
        groups = []
        for tool in TOOLS:
            rows = {i: r for (name, i, t), r in runs.items() if (name, t) == (task, tool)}
            groups.append(rows)
            times = [r["elapsed_ms"] for r in rows.values() if r["status"] == "ok"]
            print(f"  {tool}: {len(times)}/{len(rows)} correct", end="")
            if times:
                print(f", mean {mean(times):.1f} ms, median {median(times):.1f} ms", end="")
            for field in ("text_tokens", "image_tokens", "images"):
                values = [r[field] for r in rows.values() if r[field] is not None]
                avg = f"{mean(values):.1f}" if values else "N/A"
                print(f", mean {field} {avg} (n={len(values)})", end="")
            print()
        cli, cua = groups
        shared = cli.keys() & cua.keys()
        if any(cli[i]["expected"] != cua[i]["expected"] for i in shared):
            raise SystemExit(f"Different expectations for {task}")
        paired = [i for i in shared if cli[i]["status"] == cua[i]["status"] == "ok"]
        print(f"  matched {len(shared)}, both correct {len(paired)}")
        if paired:
            for tool, rows in zip(TOOLS, groups):
                print(f"    {tool} paired mean {mean(rows[i]['elapsed_ms'] for i in paired):.1f} ms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    summarize(read_runs(parser.parse_args().csv_path))
