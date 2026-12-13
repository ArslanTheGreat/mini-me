#!/usr/bin/env python3
"""The owner's tree rule, run on one Play parts export.

    python3 tools/p142_parts_export.py captures/snapshots/parts-<stamp>.json
    python3 scripts/tree_canopy_check.py captures/snapshots/parts-<stamp>.json

Rule: no visible canopy within 200 studs of the spawn without a visible trunk under it. A tree that
stands on its own ground passes; a canopy with its trunk hidden, or with nothing below it, fails and
is named with its position and its height. Exit 0 pass, 1 fail, 2 the file cannot be read.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

NEAR = 200.0
BELOW = 8.0
SIDEWAYS = 12.0
SPAWN_X, SPAWN_Z = 4000.0, 812.0


def read(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data.get("parts", []) if isinstance(data, dict) else data
    if not isinstance(rows, list):
        raise ValueError("%s has no list of parts" % path)
    out = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("pos") or not row.get("size"):
            continue
        out.append({
            "path": str(row.get("path") or row.get("name") or "?"),
            "pos": [float(v) for v in row["pos"]],
            "size": [float(v) for v in row["size"]],
            "visible": row.get("visible", True) not in (False, 0, "0"),
        })
    return out


def is_canopy(path: str) -> bool:
    leaf = path.rsplit(".", 1)[-1].lower()
    return "canopy" in leaf or "crown" in leaf


def is_trunk(path: str) -> bool:
    return "trunk" in path.rsplit(".", 1)[-1].lower()


def spawn_of(parts: list[dict]) -> tuple[float, float]:
    for part in parts:
        if part["path"].rsplit(".", 1)[-1] == "HG_Spawn":
            return part["pos"][0], part["pos"][2]
    return SPAWN_X, SPAWN_Z


def faults(parts: list[dict], near: float | None = NEAR) -> list[str]:
    """Every visible canopy with no visible trunk under it. `near` of None reads the whole place."""
    sx, sz = spawn_of(parts)
    canopies = [p for p in parts if p["visible"] and is_canopy(p["path"])
                and (near is None or math.hypot(p["pos"][0] - sx, p["pos"][2] - sz) <= near)]
    trunks = [p for p in parts if p["visible"] and is_trunk(p["path"])]
    found = []
    for canopy in canopies:
        cx, cy, cz = canopy["pos"]
        bottom = cy - canopy["size"][1] / 2
        under = [t for t in trunks
                 if abs(t["pos"][0] - cx) <= SIDEWAYS and abs(t["pos"][2] - cz) <= SIDEWAYS
                 and bottom - BELOW <= t["pos"][1] + t["size"][1] / 2 <= bottom + BELOW]
        if not under:
            found.append("no trunk under %s at (%.1f, %.1f, %.1f), %.1f studs from the spawn"
                         % (canopy["path"], cx, cy, cz,
                            math.hypot(cx - sx, cz - sz)))
    return found


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    near: float | None = NEAR
    if "--all" in flags:
        near = None
    for flag in flags:
        if flag.startswith("--near=") or flag.startswith("--near"):
            try:
                near = float(flag.split("=", 1)[1]) if "=" in flag else near
            except (IndexError, ValueError):
                print("--near needs a distance, for example --near=400")
                return 2
    if not args:
        print(__doc__)
        return 2
    path = Path(args[0])
    try:
        parts = read(path)
    except (OSError, ValueError) as error:
        print("cannot read %s: %s" % (path, error))
        return 2
    found = faults(parts, near)
    where = "the whole place" if near is None else "%.0f studs of the spawn" % near
    if found:
        print("TREE CANOPY: %d fault(s) in %s" % (len(found), where))
        for line in found:
            print("  " + line)
        return 1
    print("TREE CANOPY OK: every visible canopy in %s has a visible trunk under it" % where)
    return 0


if __name__ == "__main__":
    sys.exit(main())
