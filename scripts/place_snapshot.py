#!/usr/bin/env python3
"""Snapshot the place's parts, and diff two snapshots so a wipe is seen before it is allowed.

    python3 scripts/place_snapshot.py take before --parts parts.json
    python3 scripts/place_snapshot.py take after  --parts parts.json
    python3 scripts/place_snapshot.py diff before after

`--parts` is a JSON list written from Studio, one row per part:

    [{"path": "Workspace.HG_Town.Bench", "name": "Bench",
      "pos": [4010, 2.15, 776], "size": [4, 1, 2]}, ...]

`path` is the full object path and is what the diff matches on; `name` is the fallback when
there is no path. Snapshots are kept as JSON in `captures/snapshots/`, so the before half of a
save survives the session that took it.

The diff prints the counts, the parts it cares most about, and one verdict:

    SAFE    nothing removed
    WATCH   something removed, under the wipe line - look, then decide
    WIPE    a removal big enough to be lost work - do not save on this, and exit 1

The wipe line is the larger of 10 parts and 10% of the before count, so a small place is not
alarmed by a normal edit and a big one is not lulled by a percentage.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "captures" / "snapshots"
MOVE = 0.01
WIPE_FLOOR = 10
WIPE_SHARE = 0.10


def read_parts(path: Path) -> list[dict]:
    """The part list in one export file, checked enough that a bad export fails loudly."""
    try:
        parts = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ValueError("cannot read %s: %s" % (path, error)) from error
    if isinstance(parts, dict):
        parts = parts.get("parts", [])
    if not isinstance(parts, list) or not parts:
        raise ValueError("%s has no list of parts" % path)
    for index, part in enumerate(parts):
        if not isinstance(part, dict) or not (part.get("path") or part.get("name")):
            raise ValueError("part %d in %s has no name or path" % (index, path))
    return parts


def key(part: dict) -> str:
    return str(part.get("path") or part.get("name"))


def dist(a: list, b: list) -> float:
    """Distance between two [x, y, z] points; a missing or short row counts as no move."""
    if not isinstance(a, list) or not isinstance(b, list) or len(a) < 3 or len(b) < 3:
        return 0.0
    return math.sqrt(sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)))


def index(parts: list[dict]) -> dict[str, dict]:
    found: dict[str, dict] = {}
    for part in parts:
        name = key(part)
        if name in found:
            raise ValueError("two parts share the name %s, so a diff cannot tell them apart"
                             % name)
        found[name] = part
    return found


def compare(before: list[dict], after: list[dict]) -> dict:
    """What changed between two part lists. Keys only: added, removed, moved, resized."""
    old, new = index(before), index(after)
    moved, resized = [], []
    for name, part in old.items():
        if name not in new:
            continue
        if dist(part.get("pos"), new[name].get("pos")) > MOVE:
            moved.append(name)
        if dist(part.get("size"), new[name].get("size")) > MOVE:
            resized.append(name)
    return {"before": len(old), "after": len(new),
            "added": [name for name in new if name not in old],
            "removed": [name for name in old if name not in new],
            "moved": moved, "resized": resized}


def wipe_line(before_count: int) -> int:
    return max(WIPE_FLOOR, math.ceil(before_count * WIPE_SHARE))


def verdict(result: dict) -> tuple[str, str]:
    """One word and one reason, from the removed count against the wipe line."""
    removed, line = len(result["removed"]), wipe_line(result["before"])
    if not removed:
        return "SAFE", "nothing removed"
    if removed >= line:
        return "WIPE", "%d of %d parts removed, over the wipe line of %d" % (
            removed, result["before"], line)
    return "WATCH", "%d removed, under the wipe line of %d" % (removed, line)


def resolve(name: str, store: Path) -> Path:
    stored = store / (name if name.endswith(".json") else name + ".json")
    for path in (stored, Path(name)):
        if path.exists():
            return path
    raise FileNotFoundError("no snapshot called %s in %s or as a path" % (name, store))


def main() -> int:
    parser = argparse.ArgumentParser(description="Snapshot the place and diff two snapshots.")
    sub = parser.add_subparsers(dest="command", required=True)

    take = sub.add_parser("take", help="store a snapshot from a parts export")
    take.add_argument("name", help="the snapshot name, for example before")
    take.add_argument("--parts", required=True, help="the JSON list of parts from Studio")
    take.add_argument("--dir", default=str(STORE), help="where snapshots are kept")

    diff = sub.add_parser("diff", help="compare a before snapshot with an after one")
    diff.add_argument("before")
    diff.add_argument("after")
    diff.add_argument("--dir", default=str(STORE), help="where snapshots are kept")
    diff.add_argument("--limit", type=int, default=5, help="names to print per list")

    args = parser.parse_args()
    store = Path(args.dir)

    if args.command == "take":
        try:
            parts = read_parts(Path(args.parts))
        except ValueError as error:
            print("place_snapshot: %s" % error, file=sys.stderr)
            return 2
        store.mkdir(parents=True, exist_ok=True)
        target = store / (args.name + ".json")
        payload = {"taken": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                   "count": len(parts), "parts": parts}
        target.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
        print("took %s: %d parts at %s" % (target.name, len(parts), payload["taken"]))
        return 0

    try:
        before = read_parts(resolve(args.before, store))
        after = read_parts(resolve(args.after, store))
        result = compare(before, after)
    except (ValueError, FileNotFoundError) as error:
        print("place_snapshot: %s" % error, file=sys.stderr)
        return 2

    print("before: %d parts  after: %d parts" % (result["before"], result["after"]))
    for field in ("added", "removed", "moved", "resized"):
        names = result[field]
        print("%s: %d" % (field, len(names)))
        for name in names[:args.limit]:
            print("  %s" % name)

    word, reason = verdict(result)
    print("verdict: %s - %s" % (word, reason))
    return 1 if word == "WIPE" else 0


if __name__ == "__main__":
    sys.exit(main())
