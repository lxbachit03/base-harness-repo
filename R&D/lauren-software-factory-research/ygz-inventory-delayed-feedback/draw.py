"""Record a single post-diagnosis draw for a fresh trial directory."""
from datetime import datetime, timezone
import hashlib
import json
import secrets


def side(job, bits):
    return "B" if job["slot"] == (bits >> (job["wave"] - 1)) & 1 else "A"


def draw(folder, note_digest):
    contents = (folder / "initial.json").read_bytes()
    if hashlib.sha256(contents).hexdigest() != note_digest:
        raise ValueError("Changed initial diagnoses")
    saved = json.loads(contents)
    pairs = json.loads((folder / "pairs.json").read_bytes())
    if len(pairs) != 10 or {p["id"] for p in pairs} != set(saved["notes"]) or len(saved["notes"]) != 10:
        raise ValueError("Ten independent diagnoses required")
    if {(p["wave"], p["slot"]) for p in pairs} != {(w, s) for w in range(1, 6) for s in range(2)}:
        raise ValueError("Expected five pairs")
    if max(note["completed"] for note in saved["notes"].values()) >= saved["at"]:
        raise ValueError("Premature seal")
    with (folder / "allocation.json").open("x", encoding="utf-8", newline="\n") as stream:
        bits = secrets.randbits(5)
        record = dict(bits=bits, drawn=datetime.now(timezone.utc).isoformat(), initial=note_digest,
                      jobs=[dict(p, arm=side(p, bits)) for p in pairs])
        stream.write(json.dumps(record, indent=2) + "\n")
    return record
