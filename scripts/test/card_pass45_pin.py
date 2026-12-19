"""Shared reads, real Roster rows and player-view geometry for Card Audit Pass 45."""

from __future__ import annotations

import math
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


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(case, a: Path, b: Path) -> None:
    case.assertEqual(read(a), read(b), f"{a.name} differs from map copy {b.name}")


def roster_rows() -> list[dict[str, str]]:
    """Parse the real ROWS entries from Roster.luau."""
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
        row = dict(zip(keys, flat))
        rows.append(row)
    return rows


def text_width(text: str, size: float, bold: bool = False) -> float:
    """Conservative BuilderSans advance estimate for static player-fit checks."""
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


def wrap_lines(text: str, width: float, size: float, bold: bool = False) -> list[str]:
    words = text.split()
    if not words:
        return []
    lines = [words[0]]
    for word in words[1:]:
        trial = lines[-1] + " " + word
        if text_width(trial, size, bold) <= width:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def detail_metrics(inner_w: float) -> dict[str, float]:
    page_w = inner_w
    page_h = min(360.0, max(280.0, math.floor(page_w * 0.85)))
    return {
        "inner_w": inner_w,
        "page_w": page_w,
        "page_h": page_h,
        "desc_w": page_w * 0.82,
        "desc_h": page_h * 0.34,
    }


def projected_rect(offset: tuple[float, float, float], view_w: float, view_h: float,
                   card_w: float = 4.0, card_h: float | None = None) -> tuple[float, float, float, float]:
    if card_h is None:
        card_h = card_w * 200.0 / 132.0
    focal = (480.0 / 2.0) / math.tan(math.radians(35.0))
    depth = 20.0 - offset[2]
    px = view_w / 2.0 + focal * offset[0] / depth
    py = view_h / 2.0 + focal * (1.5 - offset[1]) / depth
    w = focal * card_w / depth
    h = focal * card_h / depth
    return px - w / 2.0, py - h / 2.0, px + w / 2.0, py + h / 2.0
