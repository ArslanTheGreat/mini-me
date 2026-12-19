"""Shared reads for Card Audit Pass 63: roster integrity, totals, starter/data sync and art fallback."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, ROOT, read, mirror

ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"
CARD_IDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"
MAP_CARD_IDS = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArtIds.luau"
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"
MINING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "GemkinMining.luau"
POOLS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "GemkinPools.luau"
TREE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "TreeRoute.luau"
ASSETS = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS63.md"


def between(src: str, start: str, end: str) -> str:
    return src[src.index(start):src.index(end, src.index(start))]


def roster_rows() -> list[dict[str, str]]:
    src = read(ROSTER)
    block = between(src, "local ROWS", "Roster.all")
    rows = []
    keys = ("id", "name", "family", "rarity", "role", "ability", "hair", "skin", "cloth", "style", "zone", "slot")
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith('{ "'):
            continue
        values = re.findall(r'"([^"]*)"|(\d+)', line)
        flat = [a or b for a, b in values]
        if len(flat) < 12:
            continue
        rows.append(dict(zip(keys, flat)))
    return rows


def missing_art_paths() -> list[str]:
    out = []
    for row in roster_rows():
        rel = f"assets/card-art/{row['id']}.jpg"
        if not (ROOT / "projects" / "hidden-gems-beta" / rel).is_file():
            out.append(rel)
    return out


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS63.md must exist with the audit report")
    return read(REPORT)


def listed_under(doc: str, heading: str) -> list[str]:
    start = doc.index(heading)
    rest = doc[start + len(heading):]
    stops = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i != -1]
    if stops:
        rest = rest[:min(stops)]
    return [m.group(1).strip() for m in re.finditer(r"(?m)^- `?([^`\n]+)`?\s*$", rest)]


def report_missing(doc: str) -> list[str]:
    return listed_under(doc, "### Missing art files (43)")


def data_mismatches() -> dict[str, list[str]]:
    rows = roster_rows()
    ids = {r["id"] for r in rows}
    src = read(ROSTER)
    colours = set(re.findall(r'id = "([a-z0-9_]+)"', between(src, "local COLOURS", "-- the truth table")))
    art_block = between(read(ART), "CardArt.ART = {", "-- Pass 115")
    art_ids = set(re.findall(r"([a-z0-9_]+) = 0", art_block))
    tree_ids = set(re.findall(r'id = "([a-z0-9_]+)"', read(TREE)))
    mining = set(re.findall(r"^\t([a-z][a-z0-9_]*) = profile\(", read(MINING), re.M))
    pool_src = read(POOLS)
    pool_block = between(pool_src, "local ROWS = {", "Pools.rows = {}")
    pool_girls = set()
    for m in re.finditer(r'girls = \{([^}]*)\}', pool_block):
        pool_girls.update(re.findall(r'"([a-z0-9_]+)"', m.group(1)))
    map_block = between(pool_src, "Pools.mapGirls = {", "for map, specs in Pools.mapGirls do")
    map_ids = set(re.findall(r'id = "([a-z0-9_]+)"', map_block))
    return {
        "missing_fields": sorted(r["id"] for r in rows if not all(r.get(k) for k in ("id", "name", "family", "rarity"))),
        "colour_extra": sorted(colours - ids),
        "colour_missing": sorted(ids - colours),
        "art_extra": sorted(art_ids - ids),
        "art_missing": sorted(ids - art_ids),
        "tree_extra": sorted(tree_ids - ids),
        "tree_missing": sorted(ids - tree_ids),
        "mining_extra": sorted(mining - ids),
        "mining_missing": sorted(ids - mining),
        "pool_extra": sorted(pool_girls - ids),
        "pool_missing": sorted(ids - pool_girls),
        "map_extra": sorted(map_ids - ids),
        "map_missing": sorted(ids - map_ids),
    }
