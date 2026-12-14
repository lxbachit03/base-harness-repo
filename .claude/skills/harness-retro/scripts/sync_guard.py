"""Classify proposed Harness sync files and compare the consumer's protected data."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

PROJECT = "formal-verification"
LEGACY = "docs-harness/formal-verification"
GUIDE = LEGACY + "/README.md"


def local(root, name):
    parts = name.split("/")
    if not name or "\\" in name or ":" in name or any(p in ("", ".", "..") for p in parts):
        raise ValueError(f"expected a repository-relative file path: {name!r}")
    path = root / name
    if path.resolve() != path or path.is_symlink():
        raise ValueError(f"review redirected path before sync: {name}")
    return path


def protected(root):
    hashes = {}
    for folder in (PROJECT, LEGACY):
        for path in local(root, folder).rglob("*"):
            name = path.relative_to(root).as_posix()
            if local(root, name).is_file() and name != GUIDE:
                hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes


def candidate(root, name):
    path = local(root, name)
    key = name.casefold()
    if key == LEGACY or key.startswith(LEGACY + "/"):
        return name == GUIDE
    if key == "agents.md":
        return True
    return (key.startswith(("docs-harness/", ".agents/", ".claude/"))
            and "evals" not in key.split("/") and not path.is_dir())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="consumer checkout")
    parser.add_argument("paths", nargs="*", help="proposed individual file paths, with forward slashes")
    parser.add_argument("--list", type=Path, help="UTF-8 file containing one proposed path per line")
    parser.add_argument("--before", type=Path, help="compare protected files to the pre-sync JSON report")
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("expected a checkout directory")
        current = protected(root)
        if args.before:
            before = json.loads(args.before.read_bytes())
            prior = before["protected"]
            if before["root"] != root.as_posix() or not isinstance(prior, dict):
                raise ValueError("wrong consumer or invalid pre-sync report")
            changed = sorted(k for k in prior.keys() | current.keys() if prior.get(k) != current.get(k))
            if changed:
                print(json.dumps({"changed": changed}, indent=2))
                return 1
        report = {"root": root.as_posix(), "protected": current, "review": [], "skip": []}
        if args.list:
            args.paths.extend(args.list.read_text(encoding="utf-8-sig").splitlines())
        for name in args.paths:
            report["review" if candidate(root, name) else "skip"].append(name)
        print(json.dumps(report, sort_keys=True, indent=2))
        return 0
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as exc:
        print(f"Cannot check sync: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
