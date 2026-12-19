"""Shared reads for Card Audit Pass 48: every girl's card data against Roster.luau."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"
TESTS = Path(__file__).resolve().parent


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(case, a: Path, b: Path) -> None:
    case.assertEqual(read(a), read(b), f"{a.name} differs from map copy {b.name}")


def roster_rows() -> list[dict[str, str]]:
    """Parse the real ROWS entries from Roster.luau, in roster order."""
    src = read(ROSTER)
    block = src[src.index("local ROWS") : src.index("Roster.all = {}")]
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


def roster_rank_map() -> dict[str, str]:
    """Parse the real Roster.rank table from Roster.luau."""
    src = read(ROSTER)
    if "Roster.rankLetters = {" in src:
        start = src.index("Roster.rankLetters = {") + len("Roster.rankLetters = {")
        end = src.index("}", start)
        return {name: value for name, value in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}
    start = src.index("g.rank = ({") + len("g.rank = ({")
    end = src.index("})[g.rarity]", start)
    return {name: value for name, value in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}


def card_rank_map() -> dict[str, str]:
    """Parse the card RANK table from CardArt.luau."""
    src = read(ART)
    start = src.index("local RANK = {")
    end = src.index("\n}", start)
    return {name: value for name, value in re.findall(r'(\w+) = \{ rank = "([^"]+)"', src[start:end])}


def utf8_cut(value: str, limit: int) -> str:
    """Reference for cutFaceChars: cut by Unicode characters, never mid-sequence."""
    if len(value) <= limit:
        return value
    return value[:limit]


def face_safe(value: str, fallback: str) -> str:
    """Reference for faceSafeField: control characters become spaces, ends trimmed."""
    clean = re.sub(r"[\x00-\x1f\x7f]+", " ", value)
    clean = clean.strip()
    return clean if clean else fallback


def text_width(text: str, size: float, bold: bool = False) -> float:
    units = 0.0
    for ch in text:
        if ch in " ilI1.,'|:;!":
            units += 3.1
        elif ch in "mwMW@":
            units += 8.8
        elif ch.isupper():
            units += 7.0
        elif ch in " -":
            units += 3.4
        else:
            units += 5.6
    return units * size / 12.0 * (1.06 if bold else 1.0)
