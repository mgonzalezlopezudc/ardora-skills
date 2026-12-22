#!/usr/bin/env python3
"""List tracked OMNeT++ test paths at a commit, or check per-file CSV completeness."""
import argparse
import csv
from collections import Counter
from pathlib import PurePosixPath
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--suite", action="append", help="Path under tests, e.g. protocol/ais")
    parser.add_argument("--check", metavar="CSV")
    parser.add_argument("--column", default="Repository path")
    args = parser.parse_args()
    roots = []
    for suite in args.suite or ["."]:
        part = PurePosixPath(suite)
        if part.is_absolute() or ".." in part.parts:
            parser.error("Use a relative path under tests/")
        roots.append(str("tests" / part))
    head = git("rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}").decode().strip()
    if git("rev-parse", "--show-prefix").strip():
        parser.error("Run at the ARDORA checkout root")
    raw = git("ls-tree", "-rz", "--name-only", head, "--", *roots)
    paths = {name.decode() for name in raw.split(b"\0") if name.endswith(b".test")}
    for root in roots:
        if not any(path == root or path.startswith(root + "/") for path in paths):
            parser.error(f"No .test files in {root} at {head}")
    print(f"{head}  {len(paths)} tracked .test files", file=sys.stderr)
    if not args.check:
        print(*sorted(paths), sep="\n")
        return 0
    with open(args.check, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if not rows.fieldnames or rows.fieldnames.count(args.column) != 1:
            parser.error(f"Expected one column named {args.column!r}")
        counts = Counter(row[args.column] or "" for row in rows)
    errors = {"missing": paths - counts.keys(), "unexpected": counts.keys() - paths,
              "duplicate": {path for path, n in counts.items() if n > 1}}
    for reason, names in errors.items():
        for name in sorted(names):
            print(f"{reason}: {name!r}", file=sys.stderr)
    return int(any(errors.values()))


if __name__ == "__main__":
    sys.exit(main())
