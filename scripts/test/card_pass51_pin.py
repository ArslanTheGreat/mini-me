"""Shared reads for Card Audit Pass 51: met and not-met collection states."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(case, a: Path, b: Path) -> None:
    case.assertEqual(read(a), read(b), f"{a.name} differs from map copy {b.name}")


def between(src: str, start: str, end: str) -> str:
    return src[src.index(start) : src.index(end)]


def roster_rows() -> list[dict[str, str]]:
    src = read(ROSTER)
    block = src[src.index("local ROWS") : src.index("Roster.all")]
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


def tier_counts(rows: list[dict[str, str]]) -> dict[str, int]:
    return {tier: sum(1 for r in rows if r["rarity"] == tier) for tier in ("Prism", "Radiant", "Lustrous", "Polished", "Rough")}


def family_counts(rows: list[dict[str, str]]) -> dict[str, int]:
    return {fam: sum(1 for r in rows if r["family"] == fam) for fam in ("Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant")}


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


def filter_metrics(count: int, screen_w: int) -> dict[str, int]:
    w = max(58, screen_w - 24)
    cols = max(1, min(count, (w + 6) // (58 + 6)))
    cell_w = (w - 6 * (cols - 1)) // cols
    rows = (count + cols - 1) // cols
    bar_h = rows * 44 + (rows - 1) * 6
    return {"cols": cols, "cellW": cell_w, "rows": rows, "barH": bar_h}


def grid_metrics(count: int, width: int, gap: int = 6) -> dict[str, int]:
    cols = max(1, min(count, (width + gap) // (132 + gap)))
    cell_w = max(132, min(220, (width - gap * (cols - 1)) // cols))
    cell_h = int(cell_w * 200 / 132 + 0.5)
    rows = max(1, (count + cols - 1) // cols)
    grid_h = rows * (cell_h + gap) - gap
    return {"cols": cols, "cellW": cell_w, "cellH": cell_h, "rows": rows, "gridH": grid_h}


def draw_src(src: str) -> str:
    return between(src, "function CardArt.draw(parent, g, opts)", "-- ---------------------------------------------------------------- the tap page")


def page_src(src: str) -> str:
    return between(src, "function CardArt.page(parent, g, opts)", "\nreturn CardArt")


def grid_src(src: str) -> str:
    return between(src, "function drawPageNow()", "-- ---------------------------------------------------------------- the reveal cinematic")


def count_tiers(src: str) -> str:
    return between(src, "local function makeTier(name, label)", 'makeTier("ALL", "ALL")')


def count_families(src: str) -> str:
    return between(src, "local function makeFilter(name, label)", 'makeFilter("ALL", "ALL")')
