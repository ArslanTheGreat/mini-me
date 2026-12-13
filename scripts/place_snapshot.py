#!/usr/bin/env python3
"""Snapshot the place's parts, and diff two snapshots so a wipe is seen before it is allowed.

    python3 scripts/place_snapshot.py take before
    python3 scripts/place_snapshot.py take after
    python3 scripts/place_snapshot.py diff before after
    python3 scripts/place_snapshot.py gate before after --holder PARTNER

A bare `take` reads the default export `<dir>/parts.json` (`captures/snapshots/parts.json`). If
that file is not there, the take is **refused** and nothing is stored: a save must never look
snapshotted when no part list was read. `--parts PATH` names another export.

The export is a JSON list written from Studio, one row per part:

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

`gate` is the save lock's half. It reads `SAVE-LOCK.md`, and it prints `SAVE ACK` only when all
of these hold: the lock names the holder and has not expired, the before snapshot was taken after
the lock's `SINCE`, the after snapshot is not older than the before one, and the diff is not a
`WIPE`. A missing before snapshot, or a missing after one, is refused first and by name: a save
cannot be called passed without a part list either side of it. Anything else prints `SAVE REFUSED`
and exits non-zero.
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
LOCK = ROOT / "SAVE-LOCK.md"
DEFAULT_EXPORT = "parts.json"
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


def part_name(part: dict) -> str:
    """The part's own name, without the repeat number the export adds to a shared path."""
    name = part.get("name")
    if name:
        return str(name)
    path = str(part.get("path") or "?")
    return path.rsplit(".", 1)[-1].split("#", 1)[0]


def key(part: dict) -> str:
    """A part's identity: its name and where it sits, not its place in the list.

    A path is not stable. The export numbers repeats of one path in the order it meets them, and a
    parts export may sample every Nth part, so removing one part shifts every number after it and
    a small removal reads as a wipe. Name and rounded position stay the same when a neighbour goes.
    """
    pos = part.get("pos")
    if isinstance(pos, list) and len(pos) >= 3:
        return "%s@%.1f,%.1f,%.1f" % (part_name(part), float(pos[0]), float(pos[1]), float(pos[2]))
    return str(part.get("path") or part_name(part))


def dist(a: list, b: list) -> float:
    """Distance between two [x, y, z] points; a missing or short row counts as no move."""
    if not isinstance(a, list) or not isinstance(b, list) or len(a) < 3 or len(b) < 3:
        return 0.0
    return math.sqrt(sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)))


def index(parts: list[dict]) -> dict[str, dict]:
    """One entry per identity. Two parts that share a name and a position are numbered in turn."""
    found: dict[str, dict] = {}
    for part in parts:
        name = key(part)
        if name in found:
            count = 2
            while "%s#%d" % (name, count) in found:
                count += 1
            name = "%s#%d" % (name, count)
        found[name] = part
    return found


def compare(before: list[dict], after: list[dict]) -> dict:
    """What changed between two part lists. Keys only: added, removed, moved, resized."""
    old, new = index(before), index(after)
    removed = [name for name in old if name not in new]
    added = [name for name in new if name not in old]
    moved, resized = [], []
    for name, part in old.items():
        if name not in new:
            continue
        if dist(part.get("pos"), new[name].get("pos")) > MOVE:
            moved.append(name)
        if dist(part.get("size"), new[name].get("size")) > MOVE:
            resized.append(name)
    # A part that moved is a new identity. Pair it with a part of the same name and size that is
    # in the same place shape, so a move reads as a move and not as a removal plus an addition.
    for name in list(removed):
        part = old[name]
        for other in added:
            if part_name(part) != part_name(new[other]):
                continue
            if dist(part.get("size"), new[other].get("size")) > MOVE:
                continue
            moved.append(name)
            removed.remove(name)
            added.remove(other)
            break
    return {"before": len(old), "after": len(new),
            "added": added, "removed": removed,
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


def read_lock(path: Path) -> tuple[str, datetime, datetime]:
    """The holder and the two times in SAVE-LOCK.md, or a ValueError saying what is wrong."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError("cannot read %s: %s" % (path, error)) from error
    found: dict[str, str] = {}
    for line in text.splitlines():
        head, _, tail = line.partition(":")
        if head.strip().upper() in ("HOLDER", "SINCE", "EXPIRES"):
            found[head.strip().upper()] = tail.strip()
    missing = [name for name in ("HOLDER", "SINCE", "EXPIRES") if not found.get(name)]
    if missing:
        raise ValueError("%s has no %s" % (path, " or ".join(missing)))
    times = []
    for name in ("SINCE", "EXPIRES"):
        try:
            times.append(datetime.strptime(found[name].replace(" local", ""), "%Y-%m-%d %H:%M"))
        except ValueError:
            raise ValueError("%s: %s is not a YYYY-MM-DD HH:MM time" % (path, name)) from None
    return found["HOLDER"], times[0], times[1]


def snapshot(path: Path) -> tuple[list[dict], datetime]:
    """A stored snapshot: its parts, and the time it was taken from its own file."""
    parts = read_parts(path)
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        taken = datetime.fromisoformat(str(payload["taken"]))
    except (OSError, ValueError, KeyError, TypeError):
        raise ValueError("%s has no 'taken' time, so it cannot be tied to the lock" % path) from None
    return parts, taken


def gate(before_name: str, after_name: str, lock_path: Path, store: Path,
         holder: str) -> tuple[int, list[str]]:
    """Acknowledge a save only with a snapshot under the lock and a diff that is not a wipe."""
    try:
        before_path = resolve(before_name, store)
    except FileNotFoundError as error:
        return 2, ["SAVE REFUSED - %s" % error,
                   "SAVE REFUSED - a save with no before snapshot has no half to compare, so it is "
                   "not passed. Take one with `take %s` before the save." % before_name]
    try:
        after_path = resolve(after_name, store)
    except FileNotFoundError as error:
        return 2, ["SAVE REFUSED - %s" % error,
                   "SAVE REFUSED - a save with no after snapshot is not proved, so it is not "
                   "passed. Take one with `take %s` after the save." % after_name]

    try:
        held, since, expires = read_lock(lock_path)
        before, taken_before = snapshot(before_path)
        after, taken_after = snapshot(after_path)
    except (ValueError, FileNotFoundError) as error:
        return 2, ["SAVE REFUSED - %s" % error]

    now = datetime.now().replace(second=0, microsecond=0)
    if held.lower() != holder.lower():
        return 2, ["SAVE REFUSED - the lock is held by %s, not %s" % (held, holder)]
    if now >= expires:
        return 2, ["SAVE REFUSED - the lock expired at %s; take it again before you save"
                   % expires.strftime("%Y-%m-%d %H:%M")]
    if taken_before < since:
        return 2, ["SAVE REFUSED - the before snapshot was taken at %s, before the lock's SINCE %s"
                   % (taken_before.strftime("%Y-%m-%d %H:%M"), since.strftime("%Y-%m-%d %H:%M"))]
    if taken_after < taken_before:
        return 2, ["SAVE REFUSED - the after snapshot is older than the before snapshot"]

    result = compare(before, after)
    word, reason = verdict(result)
    lines = ["before: %d parts  after: %d parts" % (result["before"], result["after"]),
             "added: %d  removed: %d  moved: %d  resized: %d" % (
                 len(result["added"]), len(result["removed"]),
                 len(result["moved"]), len(result["resized"]))]
    if word == "WIPE":
        return 1, lines + ["SAVE REFUSED - %s. The save does not stand." % reason]
    return 0, lines + ["SAVE ACK - %s, held by %s until %s" % (
        reason, held, expires.strftime("%Y-%m-%d %H:%M"))]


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
    take.add_argument("--parts", default=None,
                      help="the JSON list of parts from Studio (default: <dir>/%s)" % DEFAULT_EXPORT)
    take.add_argument("--dir", default=str(STORE), help="where snapshots are kept")

    diff = sub.add_parser("diff", help="compare a before snapshot with an after one")
    diff.add_argument("before")
    diff.add_argument("after")
    diff.add_argument("--dir", default=str(STORE), help="where snapshots are kept")
    diff.add_argument("--limit", type=int, default=5, help="names to print per list")

    gate_cmd = sub.add_parser("gate", help="acknowledge a save only with a snapshot and no wipe")
    gate_cmd.add_argument("before")
    gate_cmd.add_argument("after")
    gate_cmd.add_argument("--holder", required=True, help="the name the lock must carry")
    gate_cmd.add_argument("--lock", default=str(LOCK), help="the save lock file")
    gate_cmd.add_argument("--dir", default=str(STORE), help="where snapshots are kept")

    args = parser.parse_args()
    store = Path(args.dir)

    if args.command == "gate":
        code, lines = gate(args.before, args.after, Path(args.lock), store, args.holder)
        for line in lines:
            print(line)
        return code

    if args.command == "take":
        parts_path = Path(args.parts) if args.parts else store / DEFAULT_EXPORT
        try:
            parts = read_parts(parts_path)
        except ValueError as error:
            print("place_snapshot: REFUSED - %s" % error, file=sys.stderr)
            if not args.parts:
                print("place_snapshot: no --parts was given, so I read the default export %s. "
                      "Export the part list from Studio to that path, or name the file with "
                      "--parts." % parts_path, file=sys.stderr)
            print("place_snapshot: nothing was stored. A save with no before snapshot cannot be "
                  "acknowledged.", file=sys.stderr)
            return 2
        store.mkdir(parents=True, exist_ok=True)
        target = store / (args.name + ".json")
        payload = {"taken": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                   "count": len(parts), "parts": parts}
        target.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
        print("took %s: %d parts at %s, read from %s" % (target.name, len(parts),
                                                          payload["taken"], parts_path))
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
