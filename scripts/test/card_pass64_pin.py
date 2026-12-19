"""Shared reads for Card Audit Pass 64: no-art page flow, drawn fallback, obtainable paths and drift guard."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CARD_IDS, MAP_CARD_IDS,
    SERVER, MAP_SERVER, MINING, POOLS, TREE, ASSETS, between, roster_rows,
    missing_art_paths, read, mirror,
)
from card_pass61_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP
from card_pass45_pin import text_width, wrap_lines
from card_pass62_pin import detail_title_width, detail_inner_w

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS64.md"
DRIFT = Path(__file__).resolve().parent / "test_card_pass64_drift_guard.py"

EIGHT = ["brannoc", "corin", "ines", "odile", "orla", "rook", "sable", "tamsin"]
EXPECTED_RANKS = {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18}
EXPECTED_FAMILIES = {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7}


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS64.md must exist with the pass 64 report")
    return read(REPORT)


def report_girls(doc: str) -> dict[str, str]:
    out = {}
    for line in doc.splitlines():
        m = re.match(r"^- `([a-z0-9_]+)` \| (.+)$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def report_missing(doc: str) -> list[str]:
    start = doc.index("### Missing art files (43)")
    rest = doc[start + len("### Missing art files (43)"):]
    stops = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i != -1]
    if stops:
        rest = rest[:min(stops)]
    return [m.group(1).strip() for m in re.finditer(r"(?m)^- `?([^`\n]+)`?\s*$", rest)]


def card_rank_map() -> dict[str, str]:
    src = read(ART)
    start = src.index("local RANK = {")
    end = src.index("\n}", start)
    return {name: value for name, value in re.findall(r'(\w+) = \{ rank = "([^"]+)"', src[start:end])}


def card_rank_colours() -> dict[str, tuple[int, int, int]]:
    src = read(ART)
    start = src.index("local RANK = {")
    end = src.index("\n}", start)
    out = {}
    for m in re.finditer(r'(\w+) = \{ rank = "[^"]+", colour = Color3\.fromRGB\((\d+), (\d+), (\d+)\)', src[start:end]):
        out[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
    return out


def roster_rank_map() -> dict[str, str]:
    src = read(ROSTER)
    if "Roster.rankLetters = {" in src:
        start = src.index("Roster.rankLetters = {") + len("Roster.rankLetters = {")
        end = src.index("}", start)
        return {name: value for name, value in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}
    start = src.index("g.rank = ({") + len("g.rank = ({")
    end = src.index("})[g.rarity]", start)
    return {name: value for name, value in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}


def roster_rank_letters() -> dict[str, str]:
    src = read(ROSTER)
    if "Roster.rankLetters = {" not in src:
        return {}
    start = src.index("Roster.rankLetters = {") + len("Roster.rankLetters = {")
    end = src.index("}", start)
    return {name: value for name, value in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}


def family_colours() -> dict[str, tuple[int, int, int]]:
    src = read(ROSTER)
    start = src.index("Roster.familyColour = {")
    end = src.index("}", start)
    return {m.group(1): (int(m.group(2)), int(m.group(3)), int(m.group(4)))
            for m in re.finditer(r'(\w+) = Color3\.fromRGB\((\d+), (\d+), (\d+)\)', src[start:end])}


def family_crests() -> dict[str, str]:
    src = read(ROSTER)
    start = src.index("Roster.familyCrest = {")
    end = src.index("}", start)
    return {m.group(1): m.group(2) for m in re.finditer(r'(\w+) = "([a-z]+)"', src[start:end])}


def zones_built() -> dict[str, bool]:
    src = read(ROSTER)
    start = src.index("Roster.zones = {")
    end = src.index("\n}\n", start)
    return {m.group(1): m.group(2) == "true"
            for m in re.finditer(r'(\w+) = \{ name = "[^"]+", base = Vector3\.new\([^)]*\), built = (true|false)', src[start:end])}


def tree_ids() -> set[str]:
    return set(re.findall(r'id = "([a-z0-9_]+)"', read(TREE)))


def pool_ids() -> set[str]:
    src = read(POOLS)
    block = between(src, "local ROWS = {", "Pools.rows = {}")
    out = set()
    for m in re.finditer(r"girls = \{([^}]*)\}", block):
        out.update(re.findall(r'"([a-z0-9_]+)"', m.group(1)))
    return out


def map_pool_ids() -> set[str]:
    src = read(POOLS)
    block = between(src, "Pools.mapGirls = {", "for map, specs in Pools.mapGirls do")
    return set(re.findall(r'id = "([a-z0-9_]+)"', block))


def colour_ids() -> set[str]:
    src = read(ROSTER)
    return set(re.findall(r'id = "([a-z0-9_]+)"', between(src, "local COLOURS", "-- the truth table")))


def card_art_ids() -> set[str]:
    return set(re.findall(r"([a-z0-9_]+) = 0", between(read(ART), "CardArt.ART = {", "-- Pass 115")))


def tree_stop_rows() -> dict[str, tuple[float, float, float]]:
    out = {}
    for m in re.finditer(r'id = "([a-z0-9_]+)".*?pos = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)', read(TREE)):
        out[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
    return out


def find_rows(rows: list[dict[str, str]] | None = None) -> dict[str, bool]:
    rows = rows or roster_rows()
    zones = zones_built()
    stops = tree_stop_rows()
    out = {}
    for row in rows:
        if not zones.get(row["zone"], False):
            out[row["id"]] = False
        elif row["zone"] == "tree":
            out[row["id"]] = row["id"] in stops
        else:
            out[row["id"]] = True
    return out


def obtainable_rows(rows: list[dict[str, str]] | None = None, find_override: dict[str, bool] | None = None,
                    pool_override: set[str] | None = None) -> dict[str, dict[str, bool]]:
    rows = rows or roster_rows()
    finds = find_rows(rows) if find_override is None else find_override
    pools = pool_ids() if pool_override is None else pool_override
    out = {}
    for row in rows:
        gid = row["id"]
        f = bool(finds.get(gid, False))
        p = gid in pools
        out[gid] = {"find": f, "pool": p, "any": f or p}
    return out


def drift_violations(rows: list[dict[str, str]], art_paths: dict[str, str],
                     finds: dict[str, bool], pools: set[str],
                     rank_counts: dict[str, int] | None = None,
                     family_counts: dict[str, int] | None = None) -> dict[str, object]:
    if rank_counts is None:
        rank_counts = {}
        for row in rows:
            rank_counts[row["rarity"]] = rank_counts.get(row["rarity"], 0) + 1
    if family_counts is None:
        family_counts = {}
        for row in rows:
            family_counts[row["family"]] = family_counts.get(row["family"], 0) + 1
    missing_art = sorted(row["id"] for row in rows if not art_paths.get(row["id"]))
    no_path = sorted(row["id"] for row in rows if not finds.get(row["id"], False) and row["id"] not in pools)
    return {
        "missing_art": missing_art,
        "no_path": no_path,
        "rank_counts": rank_counts,
        "family_counts": family_counts,
        "rank_total": sum(rank_counts.values()),
        "family_total": sum(family_counts.values()),
        "rank_ok": len(rows) == 43 and sum(rank_counts.values()) == 43 and rank_counts == EXPECTED_RANKS,
        "family_ok": len(rows) == 43 and sum(family_counts.values()) == 43 and family_counts == EXPECTED_FAMILIES,
    }


def expected_rank_colour(rarity: str) -> str:
    rgb = card_rank_colours()[rarity]
    return f"rgb({rgb[0]},{rgb[1]},{rgb[2]})"


def expected_family_colour(family: str) -> str:
    rgb = family_colours()[family]
    return f"rgb({rgb[0]},{rgb[1]},{rgb[2]})"


def all_girls_report_lines() -> dict[str, str]:
    rows = roster_rows()
    ranks = roster_rank_map()
    fam_cols = family_colours()
    finds = find_rows(rows)
    pools = pool_ids()
    out = {}
    for row in rows:
        gid = row["id"]
        fc = fam_cols[row["family"]]
        out[gid] = (
            f"{row['name']} | {row['family']} | {row['rarity']} | {ranks[row['rarity']]} | "
            f"rank colour {expected_rank_colour(row['rarity'])} | family colour rgb({fc[0]},{fc[1]},{fc[2]}) | "
            f"art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | "
            f"find spot {row['zone']} OK | pool {'yes' if gid in pools else 'no'}"
        )
    return out
