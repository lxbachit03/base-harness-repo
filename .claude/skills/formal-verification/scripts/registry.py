"""Inspect formal evidence, or initialize a private consumer registry."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
PROJECT = "formal-verification"
BASE = "docs-harness/formal-verification"
PRIVATE = BASE + "/local"
FILES = ("registry.json", "evidence.json")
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


def git(root, *args):
    proc = subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                          capture_output=True, timeout=15)
    require(proc.returncode in (0, 1), proc.stderr.decode("utf-8", "replace").strip() or "Git failed")
    return proc


def base_checkout(root):
    # The improvement index exists only in the base, including offline replay exports.
    if not (root / "harness-improvements/README.md").is_file() or (root / "docs-harness/.base-revision").exists():
        return False
    return not (root / ".git").exists() or git(
        root, "ls-files", "--error-unmatch", "--", "docs-harness/INDEX.md",
        "harness-improvements/README.md").returncode == 0


def location(root):
    if base_checkout(root):
        return BASE
    # An incomplete local pair must never fall back to another catalog.
    for name in (PRIVATE, PROJECT):
        folder = root / name
        if folder.is_symlink() or folder.exists():
            require(folder.resolve() == folder and folder.is_dir(), f"invalid registry directory: {name}")
            return name
    legacy = any((root / BASE / name).exists() for name in FILES)
    hint = f" Review {BASE}/ before --init legacy. Do not import base pilots." if legacy else ""
    raise ValueError(f"No personal registry in {PRIVATE}/. Use --init empty for a new project.{hint}")


def load(root, folder, filename, field):
    path = local(root, f"{folder}/{filename}")
    require(path == root / folder / filename, f"expected a regular file at {folder}/{filename}")
    data = json.loads(path.read_text(encoding="utf-8-sig"),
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
    require(identifiers(models), "invalid model ID")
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


def report_digest(root, folder, selected, rows):
    # Bind temporary project baselines to this checkout. Committed evidence stays portable.
    payload = [selected, rows]
    if folder != BASE:
        payload.append(root.as_posix())
    if folder == PRIVATE:
        payload.append(folder)
    return digest(payload)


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


def inspect(root, selected=None, *, folder=None):
    folder = folder or location(root)
    models = load(root, folder, FILES[0], "models")
    evidence = load(root, folder, FILES[1], "checks")
    require(models or folder != BASE, "expected at least one named model")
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
    overall = max((r["status"] for r in reports.values()), key=EXIT.get, default="INCONCLUSIVE")
    rows = list(reports.values())
    return {"status": overall, "checks": rows, "model_filter": selected, "registry_dir": folder,
            "report_sha256": report_digest(root, folder, selected, rows)}


def compare(root, baseline, result):
    # A baseline is disposable working-tree evidence, never the saved verdict.
    prior = json.loads(baseline.read_bytes(), object_pairs_hook=unique)
    require(isinstance(prior, dict) and isinstance(prior.get("checks"), list)
            and prior.get("registry_dir", BASE) == result["registry_dir"]
            and (prior["checks"] or result["registry_dir"] != BASE)
            and prior.get("model_filter") == result["model_filter"]
            and prior.get("report_sha256") == report_digest(
                root, result["registry_dir"], result["model_filter"], prior["checks"]),
            "expected an intact registry --json report for the same checkout and model filter")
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


def import_files(root, source):
    """Copy reviewed consumer data. Moving inputs invalidates the old fingerprints."""
    report = inspect(root, folder=source)
    require(all(not row["id"].startswith(("worker-authority.", "harness-permissions."))
                for row in report["checks"]), "base pilot checks found; do not import them")
    origin = root / source
    files = {}
    for path in origin.rglob("*"):
        name = path.relative_to(origin).as_posix()
        require(not path.is_symlink() and path.resolve() == path and path.name.casefold() != ".git",
                f"review redirected or nested Git path: {path}")
        if path.is_dir() or name.casefold() == ".gitignore" or (source == BASE and name == "README.md"):
            continue
        require(path.is_file(), f"expected regular file: {path}")
        files[name] = path.read_bytes()

    def relocate(name):
        if name.startswith(source + "/"):
            suffix = name[len(source) + 1:]
            require(suffix in files, f"review missing or reserved input before migration: {name}")
            return PRIVATE + "/" + suffix
        return name

    catalog = json.loads(files[FILES[0]])
    for model in catalog["models"].values():
        model["sources"] = [relocate(p) for p in model["sources"]]
        for check in model["checks"].values():
            check["inputs"] = [relocate(p) for p in check["inputs"]]
            check["record"] = relocate(check["record"])
    # Keep evidence.json byte-identical. Never certify the new paths here.
    files[FILES[0]] = (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode()
    return files


def initialize(root, mode):
    require((root / ".git").exists() and not base_checkout(root),
            "initialize only at the root of a consumer Git checkout")
    folder = root / PRIVATE
    require(folder.resolve() == folder and not folder.is_symlink() and not folder.exists(),
            f"preserve existing or redirected {PRIVATE}/; review or restore it instead")
    require(not git(root, "ls-files", "--", PRIVATE).stdout,
            "personal path already tracked; review the Git index before initialization")
    if mode == "empty":
        require(not (root / PROJECT).exists() and not (root / PROJECT).is_symlink()
                and not git(root, "ls-files", "--", PROJECT).stdout,
                f"review {PROJECT}/ first; use --init from-root for an existing project")
        files = {FILES[0]: b'{"version":1,"models":{}}\n', FILES[1]: b'{"version":1,"checks":{}}\n'}
    else:
        files = import_files(root, PROJECT if mode == "from-root" else BASE)

    files.setdefault("README.md", b"# Personal verification\n\nKeep a private backup outside this checkout.\n")
    files.setdefault("models/README.md", b"# Local models\n\nDeclare inputs in the personal registry.\n")
    files.setdefault("records/README.md", b"# Local records\n\nKeep commands, results, limits and observations here.\n")
    folder.mkdir(parents=True)
    # This rule also ignores itself, without editing project or user Git settings.
    with (folder / ".gitignore").open("xb") as out:
        out.write(b"*\n")
    for name in (".gitignore", *FILES):
        require(git(root, "check-ignore", "-q", "--", PRIVATE + "/" + name).returncode == 0,
                f"personal path is visible to Git: {PRIVATE}/{name}")
    for name, data in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(data)
    print(f"Created {PRIVATE}/. No files staged. Run harness-check --formal and keep a private backup.")
    if mode != "empty":
        print("Originals preserved. Review relocated inputs and stale evidence before reuse.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="checkout root (defaults to this skill's repo)")
    parser.add_argument("--model", help="one model ID, e.g. worker-authority")
    parser.add_argument("--baseline", type=Path, help="compare with a pre-edit --json report")
    parser.add_argument("--json", action="store_true", help="include observed SHA-256 values")
    parser.add_argument("--init", choices=["empty", "from-root", "legacy"],
                        help="initialize private data, optionally copying the root or older docs-harness store")
    args = parser.parse_args()
    if args.init and (args.model or args.baseline or args.json):
        parser.error("--init is separate from read-only inspection")
    try:
        root = args.root.resolve()
        if args.init:
            initialize(root, args.init)
            return 0
        result = inspect(root, args.model)
        if args.baseline:
            result["impact"] = compare(root, args.baseline, result)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        result = {"status": "INCONCLUSIVE", "error": str(exc), "checks": []}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if "error" in result:
            print(result["error"])
        else:
            print(f"Registry: {result['registry_dir']}/")
            if result["registry_dir"] == PROJECT:
                print("Previous root location. Review --init from-root for a private copy.")
            if not result["checks"]:
                print("No project models registered. No verification coverage.")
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
