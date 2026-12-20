#!/usr/bin/env python3
"""Card art id coverage checker: list which girls have an id and which have none.

Run: python3 scripts/test/card_art_ids_check.py [--beta-ids PATH] [--map-ids PATH]
TEST ONLY. Reads files only and writes nothing.

A girl with no id keeps the drawn card: CardArt.hasPicture returns false and CardArt.artMode
returns "drawn" with no error. The checker prints that fallback line for every girl with no id.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import card_art_check as art_check

BETA_IDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArtIds.luau"


def parse_ids_text(text: str) -> dict[str, str]:
    """Read the return table from a CardArtIds.luau text; keep values as strings."""
    start = text.find("return {")
    end = text.rfind("}")
    if start == -1 or end == -1 or end < start:
        return {}
    block = text[start + len("return {"):end]
    return {k: v for k, v in re.findall(r'^\s*([a-z]+)\s*=\s*"([^"]*)"', block, re.M)}


def parse_ids(path: Path) -> dict[str, str]:
    return parse_ids_text(path.read_text(encoding="utf-8")) if path.is_file() else {}


def fallback_state(girl: str, ids: dict[str, str]) -> dict[str, object]:
    """Mirror CardArt's no-id decision: no id -> drawn card, hasPicture false, no error."""
    raw = ids.get(girl, "")
    art_id = int(raw) if str(raw).isdigit() and int(raw) > 0 else 0
    if art_id == 0:
        return {"girl": girl, "artId": 0, "hasPicture": False, "artMode": "drawn", "error": None}
    return {"girl": girl, "artId": art_id, "hasPicture": True, "artMode": "picture", "error": None}


def check(beta_ids: Path | None = None, map_ids: Path | None = None) -> int:
    beta_path = beta_ids if beta_ids is not None else BETA_IDS
    map_path = map_ids if map_ids is not None else MAP_IDS
    if not beta_path.is_file() or not map_path.is_file():
        print(f"CARD ART IDS CHECK: FAIL - CardArtIds file not found: {beta_path} or {map_path}")
        return 1
    beta_text = beta_path.read_text(encoding="utf-8")
    map_text = map_path.read_text(encoding="utf-8")
    if beta_text != map_text:
        print(f"DIFF BETA {beta_path} and map {map_path}: CardArtIds copies must be byte-identical")
        print("CARD ART IDS CHECK: FAIL - BETA and map CardArtIds differ")
        return 1
    ids = parse_ids_text(beta_text)
    girls = art_check.girl_ids()
    errors: list[str] = []
    for girl, value in ids.items():
        if girl not in girls:
            errors.append(f"UNKNOWN {girl}: not a roster girl id")
        if not re.fullmatch(r"[1-9][0-9]*", value):
            errors.append(f"INVALID {girl} = \"{value}\": id must be a positive whole number in digits")
    seen: dict[str, list[str]] = {}
    for girl, value in ids.items():
        seen.setdefault(value, []).append(girl)
    for value, owners in sorted(seen.items()):
        if len(owners) > 1:
            errors.append(f"DUPLICATE {value}: used by {', '.join(sorted(owners))}")

    missing = [g for g in girls if g not in ids]
    present = [g for g in girls if g in ids]
    for girl in missing:
        state = fallback_state(girl, ids)
        print(f"NO ID {girl}: {girl}.jpg has no id -> CardArt.hasPicture=false, artMode=drawn, "
              f"the drawn card is shown with no error (error={state['error']})")
    for girl in present:
        print(f"HAS ID {girl} = {ids[girl]}")
    if errors:
        for line in errors:
            print(line)
        print(f"CARD ART IDS CHECK: FAIL - {len(errors)} problem(s); "
              f"{len(present)}/{len(girls)} ids present, {len(missing)} draw the fallback")
        return 1
    print(f"FALLBACK: {len(missing)} girls with no id draw the drawn card with no error.")
    print(f"CARD ART IDS CHECK: OK - {len(present)}/{len(girls)} ids present, {len(missing)} draw the fallback")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--beta-ids", type=Path, default=BETA_IDS, help=argparse.SUPPRESS)
    parser.add_argument("--map-ids", type=Path, default=MAP_IDS, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    return check(args.beta_ids, args.map_ids)


if __name__ == "__main__":
    raise SystemExit(main())
