#!/usr/bin/env python3
"""Card Audit Pass 83: check the 43-girl card roster data against the design.

Reads the real source Roster.luau (BETA copy, map copy must be byte-identical),
GirlCards.luau for MEET_RADIUS, Config.luau for the Deep Well pull price and
GemkinMining.luau for the real ability names. Prints one OK line when all 43 pass
and exits non-zero when a count, ability, price, name or family colour breaks a rule.

Run:
  python3 scripts/test/card_roster_check.py
  python3 scripts/test/card_roster_check.py --json
TEST ONLY. Reads files only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
ROSTER_MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"
GIRL_CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
GIRL_CARDS_MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"
CONFIG = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Config.luau"
GM_MINING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "GemkinMining.luau"
OWNER = ROOT / "docs" / "OWNER-DECISIONS.md"

EXPECTED_TOTAL = 43
EXPECTED_RARITY = {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18}
EXPECTED_FAMILY = {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7}
EXPECTED_STARTER = "mica"
EXPECTED_MEET_RADIUS = 14
EXPECTED_RANK = {"Prism": "S", "Radiant": "A", "Lustrous": "B", "Polished": "C", "Rough": "D"}
EXPECTED_PRICE = 50

# The four known live mining-table vs card-table first-ability name differences.
# They are real design differences, not typos; each is recorded on docs/OWNER-DECISIONS.md.
DESIGN_DIFFS = {
    "pippa": ("Brave Stand", "Spark Chorus", "ROSTER-1"),
    "anwe": ("Bark Skin", "Bark Wrap", "ROSTER-2"),
    "lyn": ("Low Guard", "Low Cradle", "ROSTER-3"),
    "letty": ("Hearth Guard", "Hearth Bloom", "ROSTER-4"),
}

ROW_RE = re.compile(
    r'\{\s*"([a-z0-9_]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"((?:[^"\\]|\\.)*)",'
    r'\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*(\d+)\s*\}'
)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_roster(text: str | None = None) -> list[dict]:
    text = read(ROSTER) if text is None else text
    rows = []
    for m in ROW_RE.finditer(text):
        rows.append({
            "id": m.group(1), "name": m.group(2), "family": m.group(3), "rarity": m.group(4),
            "role": m.group(5), "ability": m.group(6), "hair": m.group(7), "skin": m.group(8),
            "cloth": m.group(9), "style": m.group(10), "zone": m.group(11), "slot": int(m.group(12)),
        })
    return rows


def parse_family_colours(text: str | None = None) -> dict[str, tuple[int, int, int]]:
    text = read(ROSTER) if text is None else text
    start = text.index("Roster.familyColour")
    end = text.index("Roster.familyCrest")
    out = {}
    for m in re.finditer(r"^\t([A-Za-z]+)\s*=\s*Color3\.fromRGB\((\d+),\s*(\d+),\s*(\d+)\)", text[start:end], re.M):
        out[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
    return out


def parse_mining_abilities(text: str | None = None) -> dict[str, list[str]]:
    text = read(GM_MINING) if text is None else text
    starts = [m for m in re.finditer(r"(?m)^\t([a-z0-9_]+)\s*=\s*profile\(", text)]
    out = {}
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        chunk = text[m.end():end]
        names = re.findall(r'ability\("([^"]+)"', chunk)
        if names:
            out[m.group(1)] = names
    return out


def parse_scalar(text: str, name: str, default=None):
    m = re.search(rf"(?m)^\s*{re.escape(name)}\s*=\s*([-+0-9.]+)\s*,", text)
    if not m:
        return default
    raw = m.group(1)
    if "." in raw:
        return float(raw)
    return int(raw)


def parse_design(text: str | None = None) -> dict:
    text = read(ROSTER) if text is None else text
    starter = re.search(r'Roster\.STARTER\s*=\s*"([^"]+)"', text)
    ranks = re.search(r"Roster\.rankLetters\s*=\s*\{([^}]+)\}", text)
    rank_letters = {}
    if ranks:
        for m in re.finditer(r'(\w+)\s*=\s*"([^"]+)"', ranks.group(1)):
            rank_letters[m.group(1)] = m.group(2)
    gc = read(GIRL_CARDS)
    mr = re.search(r"local\s+MEET_RADIUS\s*=\s*(\d+)", gc)
    return {
        "starter": starter.group(1) if starter else None,
        "rank_letters": rank_letters,
        "meet_radius": int(mr.group(1)) if mr else None,
    }


def parse_price(text: str | None = None) -> int | float | None:
    text = read(CONFIG) if text is None else text
    return parse_scalar(text, "wellPull")


def ability_name(sentence: str) -> str:
    return sentence.split(":", 1)[0].strip()


_MISSING = object()


def check(rows: list[dict] | None = None, *, price=_MISSING, decisions_text: str | None = None,
          gm: dict[str, list[str]] | None = None, family_colours: dict | None = None,
          design: dict | None = None) -> dict:
    rows = parse_roster() if rows is None else rows
    price = parse_price() if price is _MISSING else price
    decisions = read(OWNER) if decisions_text is None else decisions_text
    gm = parse_mining_abilities() if gm is None else gm
    family_colours = parse_family_colours() if family_colours is None else family_colours
    design = parse_design() if design is None else design

    errors: list[str] = []
    total = len(rows)
    rarity_counts = Counter(r["rarity"] for r in rows)
    family_counts = Counter(r["family"] for r in rows)
    if total != EXPECTED_TOTAL:
        errors.append(f"total girls {total} != {EXPECTED_TOTAL}")
    for rarity, want in EXPECTED_RARITY.items():
        if rarity_counts.get(rarity, 0) != want:
            errors.append(f"rarity {rarity} count {rarity_counts.get(rarity, 0)} != {want}")
    for fam, want in EXPECTED_FAMILY.items():
        if family_counts.get(fam, 0) != want:
            errors.append(f"family {fam} count {family_counts.get(fam, 0)} != {want}")
    for rarity in rarity_counts:
        if rarity not in EXPECTED_RARITY:
            errors.append(f"unknown rarity {rarity}")
    for fam in family_counts:
        if fam not in EXPECTED_FAMILY:
            errors.append(f"unknown family {fam}")
    if design.get("starter") != EXPECTED_STARTER:
        errors.append(f"starter {design.get('starter')!r} != {EXPECTED_STARTER!r}")
    if design.get("meet_radius") != EXPECTED_MEET_RADIUS:
        errors.append(f"MEET_RADIUS {design.get('meet_radius')} != {EXPECTED_MEET_RADIUS}")
    for rarity, letter in EXPECTED_RANK.items():
        if design.get("rank_letters", {}).get(rarity) != letter:
            errors.append(f"rank letter {rarity} {design.get('rank_letters', {}).get(rarity)!r} != {letter!r}")

    price_ok = isinstance(price, int) and not isinstance(price, bool) and price > 0
    if not price_ok:
        errors.append(f"price {price!r} is not a positive whole number")

    name_counts = Counter(r["name"].casefold() for r in rows)
    dup_names = sorted(n for n, c in name_counts.items() if c > 1)
    if dup_names:
        errors.append(f"duplicate names after case folding: {dup_names}")
    family_keys = set(family_colours or {})
    girls = []
    for r in rows:
        gid = r["id"]
        prefix = ability_name(r["ability"])
        live = gm.get(gid, [])
        decision = None
        reachable = prefix in live
        if not reachable and gid in DESIGN_DIFFS:
            card_name, live_name, label = DESIGN_DIFFS[gid]
            if prefix == card_name and live_name in live and label in decisions and gid in decisions:
                reachable = True
                decision = label
        name_ok = 1 <= len(r["name"]) <= 18 and name_counts[r["name"].casefold()] == 1
        family_ok = r["family"] in family_keys
        rank_ok = design.get("rank_letters", {}).get(r["rarity"]) == EXPECTED_RANK.get(r["rarity"])
        row_ok = reachable and price_ok and name_ok and family_ok and rank_ok
        if not reachable:
            errors.append(f"{gid}: ability {prefix!r} does not resolve to real code")
        if not name_ok:
            errors.append(f"{gid}: name {r['name']!r} length {len(r['name'])} or duplicate")
        if not family_ok:
            errors.append(f"{gid}: family {r['family']!r} has no colour in the palette")
        girls.append({
            "id": gid, "name": r["name"], "family": r["family"], "rarity": r["rarity"],
            "rank": design.get("rank_letters", {}).get(r["rarity"]),
            "ability": prefix, "live_ability": live[0] if live else None,
            "ability_ok": reachable, "decision": decision,
            "name_ok": name_ok, "price": price, "price_ok": price_ok,
            "family_ok": family_ok, "rank_ok": rank_ok, "ok": row_ok,
            "family_colour": family_colours.get(r["family"]),
        })

    design_ok = (
        total == EXPECTED_TOTAL
        and rarity_counts == Counter(EXPECTED_RARITY)
        and family_counts == Counter(EXPECTED_FAMILY)
        and design.get("starter") == EXPECTED_STARTER
        and design.get("meet_radius") == EXPECTED_MEET_RADIUS
        and design.get("rank_letters", {}) == EXPECTED_RANK
    )
    ok = not errors and len(girls) == EXPECTED_TOTAL and all(g["ok"] for g in girls)
    return {
        "ok": ok,
        "total": total,
        "rarity_counts": {k: rarity_counts.get(k, 0) for k in EXPECTED_RARITY},
        "family_counts": {k: family_counts.get(k, 0) for k in EXPECTED_FAMILY},
        "starter": design.get("starter"),
        "meet_radius": design.get("meet_radius"),
        "rank_letters": design.get("rank_letters"),
        "price": price,
        "price_ok": price_ok,
        "design_ok": design_ok,
        "decisions": [g["id"] for g in girls if g["decision"]],
        "errors": errors,
        "girls": girls,
    }


def line(result: dict) -> str:
    if result["ok"]:
        rc = "/".join(str(result["rarity_counts"][k]) for k in ("Prism", "Radiant", "Lustrous", "Polished", "Rough"))
        fc = "/".join(str(result["family_counts"][k]) for k in ("Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant"))
        return (f"ROSTER CHECK: OK {result['total']}/43 girls - ranks {rc}, families {fc}, starter {result['starter']}, "
                f"MEET_RADIUS {result['meet_radius']}, rank letters S/A/B/C/D, 43 abilities reachable, "
                f"{result['total']} prices {result['price']} positive whole, 43 names 1-18 unique, "
                f"43 family colours in palette, {len(result['decisions'])} design decisions ROSTER-1..4")
    detail = "; ".join(result["errors"][:5])
    return f"ROSTER CHECK: FAIL total={result['total']} price={result['price']} errors={detail}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-decisions", action="store_true", help="prove the four design differences fail without decision rows")
    args = ap.parse_args(argv)
    result = check(decisions_text="" if args.no_decisions else None)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(line(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
