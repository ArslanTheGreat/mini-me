"""Shared helpers for card audit pass 41 guard rounds (TEST ONLY)."""
from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
ART = BETA / "src" / "shared" / "CardArt.luau"
MAP_ART = MAP / "Shared" / "CardArt.luau"
CARDS = BETA / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = MAP / "Client" / "GirlCardsClient.luau"
COMP = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = MAP / "Client" / "GirlCompanions.luau"
SERVER = BETA / "src" / "server" / "GirlCards.luau"
MAP_SERVER = MAP / "Server" / "GirlCards.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def offsets(src: str) -> list[tuple[float, float, float]]:
    block = re.search(r"local OFFSETS = \{\n(.*?)\n\}", src, re.S)
    if not block:
        raise AssertionError("OFFSETS is missing")
    rows = re.findall(r"CFrame\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block.group(1))
    if len(rows) != 3:
        raise AssertionError("expected three OFFSETS rows")
    return [tuple(float(v) for v in row) for row in rows]


def projected_rect(offset: tuple[float, float, float], view_w: float, view_h: float,
                   camera_depth: float = 20.0, card_scale: float = 4.0) -> tuple[float, float, float, float]:
    focal = (view_h / 2.0) / math.tan(math.radians(35.0))
    depth = camera_depth - offset[2]
    width = focal * card_scale / depth
    height = focal * (card_scale * 200.0 / 132.0) / depth
    cx = view_w / 2.0 + focal * offset[0] / depth
    cy = view_h / 2.0 + focal * (1.5 - offset[1]) / depth
    return (cx - width / 2.0, cy - height / 2.0, cx + width / 2.0, cy + height / 2.0)


def overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float],
            gap: float = 0.0) -> bool:
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def grid_layout(view_w: float) -> tuple[int, int, int]:
    grid_w = view_w - 30.0
    cols = max(2, min(8, int((grid_w + 6) // 176)))
    card_w = max(132, min(220, int((grid_w - 6 * (cols - 1)) // cols)))
    card_h = int(card_w * 200.0 / 132.0 + 0.5)
    return cols, card_w, card_h
