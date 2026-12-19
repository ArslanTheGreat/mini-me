"""Shared source reads and phone-touch geometry for Card Audit Pass 46."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import (  # noqa: F401
    ART,
    MAP_ART,
    ROSTER,
    CLIENT,
    MAP_CLIENT,
    COMP,
    MAP_COMP,
    read,
    mirror,
    roster_rows,
    text_width,
)

CARD_IDS = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems" / "Shared" / "CardArtIds.luau"
ASSET_DIR = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems-beta" / "assets" / "card-art"


def filter_metrics(count: int, screen_w: int) -> dict[str, int]:
    w = max(58, screen_w - 24)
    cols = max(1, min(count, (w + 6) // (58 + 6)))
    cell_w = (w - 6 * (cols - 1)) // cols
    rows = (count + cols - 1) // cols
    bar_h = rows * 44 + (rows - 1) * 6
    return {"cols": cols, "cellW": cell_w, "rows": rows, "barH": bar_h}


def detail_panel_size(view_w: float, view_h: float) -> tuple[float, float, float, float]:
    panel_w = min(420.0, max(200.0, view_w - 24.0))
    panel_h = max(160.0, min(700.0, view_h - 24.0))
    inner_w = panel_w - 12.0 * 2 - 4.0
    card_w = max(132.0, min(260.0, int(inner_w * 0.62)))
    card_w = min(card_w, max(132.0, min(260.0, inner_w)))
    card_h = int(card_w * 200.0 / 132.0 + 0.5)
    return panel_w, panel_h, inner_w, card_h
