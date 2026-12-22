"""Balanced four-way assignment and allow-listed views of a shared run."""
from datetime import datetime, timezone
import hashlib
from itertools import permutations
import json
import secrets

OPTIONS = list(permutations("ABCD"))


def assign(slots, choices):
    if len(choices) != 5 or not all(type(v) is int and 0 <= v < 24 for v in choices):
        raise ValueError("Expected five permutation indices")
    return [dict(j, arm=OPTIONS[choices[j["wave"] - 1]][j["slot"]]) for j in slots]


def draw(folder, expected):
    raw = (folder / "initial.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Unexpected seal")
    seal = json.loads(raw)
    slots = json.loads((folder / "slots.json").read_bytes())
    if len(slots) != 20 or {s["id"] for s in slots} != set(seal["notes"]) or len(seal["notes"]) != 20:
        raise ValueError("Missing diagnosis")
    if any(datetime.fromisoformat(n["completed"]) >= datetime.fromisoformat(seal["at"])
           for n in seal["notes"].values()):
        raise ValueError("Late first turn")
    with (folder / "allocation.json").open("x", encoding="utf-8", newline="\n") as f:
        choices = [secrets.randbelow(24) for _ in range(5)]
        allocation = dict(initial=expected, choices=choices, drawn=datetime.now(timezone.utc).isoformat(),
                          jobs=assign(slots, choices))
        f.write(json.dumps(allocation, indent=2) + "\n")
    return allocation


def expose(arm, rows, examples):
    """Extract disjoint catalog and trace channels. Do not include the treatment label."""
    if arm not in ("A", "B", "C", "D"):
        raise ValueError(arm)
    if not all(r["observed"] == rows[0]["observed"] for r in rows):
        raise ValueError("Inconsistent deployment metadata")
    data = {}
    if arm in ("B", "D"):
        data["catalog"] = {k: rows[0]["observed"][k] for k in ("setName","collection","options","indexes")}
    if arm in ("C", "D"):
        traces = []
        for case, row in zip(examples, rows, strict=True):
            if row["name"] != case["Name"]:
                raise ValueError("Unmatched request data")
            steps = []
            for inputs, step in zip(case["Steps"], row["steps"], strict=True):
                replies = []
                for response in step["responses"]:
                    replies.append({k: v for k, v in response.items()
                                    if k in ("aligned", "success", "response", "error", "fault", "code", "writes")})
                steps.append(dict(requests=inputs, replies=replies, after=step["after"]))
            traces.append(dict(name=row["name"], before=row["before"], steps=steps))
        data["execution"] = traces
    return data


def payload(arm, rows, examples):
    return (json.dumps(expose(arm, rows, examples), separators=(",", ":")) + "\n").encode()
