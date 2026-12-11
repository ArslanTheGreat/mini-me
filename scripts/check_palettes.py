#!/usr/bin/env python3
"""Check the operator's truth table, research/cards/palettes.json, and the Roster it feeds.

Prints: the 43 ids, the heritage spread, duplicates of skin inside one heritage group, cloth colours per
family, and that every colour is a 6-digit hex. Exit code 1 when a rule fails.
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PALETTES = ROOT / "research" / "cards" / "palettes.json"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
FIELDS = ("hair", "cloth", "skin", "iris", "trim")
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")

WANT = {
    "Black": 8,
    "Latina": 7,
    "East Asian": 6,
    "South Asian": 4,
    "Middle Eastern": 3,
    "Mixed, Black and white": 5,
}


def main() -> int:
    rows = json.loads(PALETTES.read_text(encoding="utf-8"))
    fails: list[str] = []
    print(f"palettes: {len(rows)} rows")
    if len(rows) != 43:
        fails.append(f"expected 43 rows, found {len(rows)}")

    ids = [r["id"] for r in rows]
    if len(set(ids)) != len(ids):
        fails.append("duplicate id in palettes.json")

    for r in rows:
        for field in FIELDS:
            if not HEX.match(str(r.get(field, ""))):
                fails.append(f"{r['id']}.{field} is not a 6-digit hex: {r.get(field)!r}")
        if not r.get("heritage"):
            fails.append(f"{r['id']} has no heritage")

    spread = collections.Counter(r["heritage"] for r in rows)
    print("heritage spread:")
    for name, count in sorted(spread.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {count:2d}  {name}")
    for name, want in WANT.items():
        if spread.get(name, 0) != want:
            fails.append(f"heritage {name}: expected {want}, found {spread.get(name, 0)}")
    white = sum(n for k, n in spread.items() if k.startswith("White"))
    if white != 10:
        fails.append(f"white girls: expected 10, found {white}")

    by_heritage: dict[str, list[str]] = collections.defaultdict(list)
    for r in rows:
        by_heritage[r["heritage"]].append(r["skin"].lower())
    dups = {
        k: [s for s, n in collections.Counter(v).items() if n > 1]
        for k, v in by_heritage.items()
        if len(set(v)) != len(v)
    }
    print(f"duplicate skin inside one heritage: {dups or 'none'}")
    if dups:
        fails.append(f"duplicate skin inside a heritage group: {dups}")

    by_family: dict[str, list[str]] = collections.defaultdict(list)
    for r in rows:
        by_family[r["family"]].append(r["cloth"].lower())
    print("cloth per family (girls, distinct):")
    for name, cloths in sorted(by_family.items()):
        print(f"  {name:8s} {len(cloths):2d} girls, {len(set(cloths)):2d} distinct")
        if len(set(cloths)) != len(cloths):
            fails.append(f"family {name} shares a cloth colour")

    roster = ROSTER.read_text(encoding="utf-8")
    in_roster = len(re.findall(r'\{ id = "\w+", heritage = "[^"]+", hair = Color3\.fromRGB', roster))
    print(f"Roster COLOURS rows: {in_roster}")
    if in_roster != 43:
        fails.append(f"Roster COLOURS has {in_roster} rows, expected 43")
    for girl_id in ids:
        if f'id = "{girl_id}"' not in roster:
            fails.append(f"{girl_id} is missing from Roster")
    skins = re.findall(r'\{ id = "(\w+)", heritage = "[^"]+", hair = .*?skin = Color3\.fromRGB\((\d+), (\d+), (\d+)\)', roster)
    print(f"skin colours handed to Chibi ({len(skins)}):")
    for girl_id, r, g_, b in skins:
        print(f"  {girl_id:9s} #{int(r):02x}{int(g_):02x}{int(b):02x}  rgb({r}, {g_}, {b})")
    if len(skins) != 43:
        fails.append(f"expected 43 skin colours in Roster, found {len(skins)}")

    if "heritage" not in roster:
        fails.append("Roster does not carry heritage")

    if fails:
        print("\nFAIL")
        for line in fails:
            print("  - " + line)
        return 1
    print("\nPASS: 43 ids, hex clean, no shared skin in a heritage, no shared cloth in a family")
    return 0


if __name__ == "__main__":
    sys.exit(main())
