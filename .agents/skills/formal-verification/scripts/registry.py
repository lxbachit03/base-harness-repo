"""Compare recorded verification inputs with local files without running tools or writing snapshots."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
FOLDER = "docs-harness/formal-verification"
EXIT = {"CURRENT": 0, "STALE": 1, "INCONCLUSIVE": 2}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def local(root, name):
    require(isinstance(name, str) and name.strip() and not name.startswith("@")
            and not any(c in name for c in "\\:\0")
            and not {"", ".", ".."}.intersection(name.split("/")), f"invalid repository path: {name!r}")
    path = (root / name).resolve()
    require(path.is_relative_to(root), f"path outside repository: {name}")
    return path


def load(root, filename, field):
    data = json.loads(local(root, f"{FOLDER}/{filename}").read_text(encoding="utf-8-sig"),
                      object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == {"version", field}
            and type(data["version"]) is int and data["version"] == 1
            and isinstance(data[field], dict), f"invalid {filename} or unsupported version")
    return data[field]


def identifiers(keys):
    return all(re.fullmatch("[a-z][a-z0-9-]*", key) for key in keys)


def string_list(items):
    return (isinstance(items, list) and all(isinstance(p, str) and p.strip() for p in items)
            and len(set(items)) == len(items))


def specifications(models):
    require(models and identifiers(models), "expected at least one named model")
    for model_id, model in models.items():
        require(isinstance(model, dict) and set(model) == {"name", "sources", "checks"}
                and isinstance(model["name"], str) and model["name"].strip()
                and model["sources"] and string_list(model["sources"]), f"invalid model: {model_id}")
        checks = model["checks"]
        require(isinstance(checks, dict) and checks and identifiers(checks),
                f"invalid checks: {model_id}")
        graph = {}
        for key, check in checks.items():
            label = f"{model_id}.{key}"
            require(isinstance(check, dict) and set(check) - {"requires"} ==
                    {"skill", "claim", "inputs", "record"}
                    and all(isinstance(check[k], str) and check[k].strip()
                            for k in ("skill", "claim", "record"))
                    and identifiers([check["skill"]]) and check["inputs"]
                    and string_list(check["inputs"]), f"invalid check: {label}")
            deps = check.get("requires", [])
            require(string_list(deps) and set(deps) <= checks.keys(),
                    f"invalid prerequisites: {label}")
            graph[key] = deps
        for key in TopologicalSorter(graph).static_order():
            yield model_id, key, checks[key]


def digest(obj):
    data = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def fingerprint(root, name):
    try:
        path = local(root, name)
        # Match the Z3 convention across Windows and Unix checkouts.
        text = path.read_text(encoding="utf-8-sig")
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return None, None
    except (OSError, UnicodeError) as exc:
        return None, str(exc)
    return hashlib.sha256(text.encode("utf-8")).hexdigest(), None


def validate_result(label, saved):
    require(isinstance(saved, dict) and set(saved) == {"revision", "verdict", "sha256"}
            and isinstance(saved["revision"], str) and re.fullmatch("[0-9a-f]{40}", saved["revision"])
            and saved["verdict"] in ("PASS", "FAIL", "INCONCLUSIVE")
            and isinstance(saved["sha256"], dict) and "@definition" in saved["sha256"]
            and all(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
                    for value in saved["sha256"].values()), f"invalid evidence: {label}")


def inspect(root, selected=None):
    models = load(root, "registry.json", "models")
    evidence = load(root, "evidence.json", "checks")
    specs = list(specifications(models))
    unknown = evidence.keys() - {f"{m}.{k}" for m, k, _ in specs}
    require(not unknown, f"unregistered evidence: {sorted(unknown)}")
    require(selected is None or selected in models, f"unknown model: {selected}")
    for label, saved in evidence.items():
        validate_result(label, saved)

    reports, cache = {}, {}
    for model_id, key, check in specs:
        if selected and model_id != selected:
            continue
        label = f"{model_id}.{key}"
        saved = evidence.get(label, {})
        sources = models[model_id]["sources"]
        observed = {"@definition": digest([label, sources, check])}
        reasons, unreadable = [], {}
        status = "CURRENT"
        for name in [*sources, *check["inputs"], check["record"]]:
            if name not in cache:
                cache[name] = fingerprint(root, name)
            observed[name], error = cache[name]
            if error:
                unreadable[name] = error
                status = "INCONCLUSIVE"
        for dep in check.get("requires", []):
            parent = f"{model_id}.{dep}"
            # Bind the comparison to the exact prerequisite result, even after a rerun.
            observed["@" + parent] = digest(evidence[parent]) if parent in evidence else None
            state = reports[parent]["status"]
            if state != "CURRENT":
                reasons.append(f"{parent} is {state}")
                status = max(status, state, key=EXIT.get)

        expected = saved.get("sha256", {})
        if not saved:
            reasons.append("no recorded evidence")
            status = "INCONCLUSIVE"
        for name in sorted(observed.keys() | expected.keys()):
            if name not in observed:
                reasons.append(f"removed from definition: {name}")
            elif name in unreadable:
                reasons.append(f"cannot read {name}: {unreadable[name]}")
            elif observed[name] is None:
                reasons.append(f"missing: {name}")
            elif saved and name not in expected:
                reasons.append(f"new input: {name}")
            elif saved and observed[name] != expected[name]:
                reasons.append(f"changed: {name}")
        if reasons and status == "CURRENT":
            status = "STALE"
        reports[label] = {
            "id": label, "model": models[model_id]["name"], "skill": check["skill"],
            "claim": check["claim"], "record": check["record"], "status": status,
            "revision": saved.get("revision"), "verdict": saved.get("verdict"),
            "reasons": reasons, "observed_sha256": observed,
            "evidence_sha256": digest(saved) if saved else None,
        }
    overall = max((r["status"] for r in reports.values()), key=EXIT.get)
    rows = list(reports.values())
    return {"status": overall, "checks": rows, "model_filter": selected,
            "report_sha256": digest([selected, rows])}


def compare(baseline, result):
    # A baseline is disposable working-tree evidence, never the saved verdict.
    prior = json.loads(baseline.read_bytes(), object_pairs_hook=unique)
    require(isinstance(prior, dict) and "checks" in prior and prior["checks"]
            and prior.get("model_filter") == result["model_filter"]
            and prior.get("report_sha256") == digest([result["model_filter"], prior["checks"]]),
            "expected an intact registry --json report with the same model filter")
    previous = unique((r["id"], r) for r in prior["checks"])
    impact = {}
    # inspect() emits prerequisites first. A changed stale input must also
    # reach replay even if the saved result and both freshness labels stayed put.
    for row in result["checks"]:
        label = row["id"]
        old = previous.pop(label, None)
        if old is None:
            reasons = ["added check"]
        else:
            before, after = old["observed_sha256"], row["observed_sha256"]
            reasons = [name for name in sorted(before.keys() | after.keys())
                       if name not in before or name not in after or before[name] != after[name]]
            if old["verdict"] != row["verdict"]:
                reasons.append("recorded verdict: %s -> %s" %
                               (old["verdict"] or "none", row["verdict"] or "none"))
            elif old["evidence_sha256"] != row["evidence_sha256"]:
                reasons.append("recorded evidence changed")
        for name in row["observed_sha256"]:
            if name.startswith("@") and name[1:] in impact and name not in reasons:
                reasons.append(name)
        if old and old["status"] != row["status"] and not reasons:
            reasons.append("freshness changed")
        if reasons:
            impact[label] = {"before": old["status"] if old else None,
                             "after": row["status"], "reasons": reasons}
    for label, old in previous.items():
        impact[label] = {"before": old["status"], "after": None, "reasons": ["removed check"]}
    return impact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="checkout root (defaults to this skill's repo)")
    parser.add_argument("--model", help="one model ID, e.g. worker-authority")
    parser.add_argument("--baseline", type=Path, help="compare with a pre-edit --json report")
    parser.add_argument("--json", action="store_true", help="include observed SHA-256 values")
    args = parser.parse_args()
    try:
        result = inspect(args.root.resolve(), args.model)
        if args.baseline:
            result["impact"] = compare(args.baseline, result)
    except (OSError, ValueError, RuntimeError) as exc:
        result = {"status": "INCONCLUSIVE", "error": str(exc), "checks": []}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if "error" in result:
            print(result["error"])
        for row in result["checks"]:
            print(f"{row['status']}  {row['id']}  {row['skill']}")
            print(f"  {row['claim']}")
            if row["revision"]:
                print(f"  Recorded {row['verdict']} at {row['revision'][:12]} in {row['record']}")
            for reason in row["reasons"]:
                print(f"  - {reason}")
        if "impact" in result:
            print(f"Changed since baseline: {len(result['impact'])}")
            for label, diff in result["impact"].items():
                print(f"  {label}  {diff['before'] or 'absent'} -> {diff['after'] or 'absent'}")
                for reason in diff["reasons"]:
                    print(f"    - {reason}")
        print(f"Freshness: {result['status']} | checks: {len(result['checks'])}")
    return EXIT[result["status"]]


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())
