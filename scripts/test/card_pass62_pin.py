"""Shared reads for Card Audit Pass 62: all 43 names fit, live ALL/rank counts, phone B companion return and locked look."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART
from card_pass45_pin import roster_rows, text_width, wrap_lines
from card_pass46_pin import filter_metrics
from card_pass61_pin import (
    ROOT, CLIENT, MAP_CLIENT, COMP, MAP_COMP, read, mirror, between,
)

PHONE_W = 280
PHONE_WIDE = 320


def draw_src(src: str) -> str:
    return between(src, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")


def page_src(src: str) -> str:
    return src[src.index("function CardArt.page("):]


def refresh_tier_src(src: str) -> str:
    return between(src, "local function refreshTierCounts()", "-- family filter")


def refresh_styles_src(src: str) -> str:
    return between(src, "local function refreshFilterStyles()", "local scroll = Instance.new")


def locked_handler_src(src: str) -> str:
    start = src.index("if not girl.met and girl.id ~= nil")
    end = src.index("clampCollectionScroll()", start)
    return src[start:end]


def locked_face_src(src: str) -> str:
    start = src.index("if not met then\n\t\tnameLabel.Text = CardArt.LOCKED_NAME")
    end = src.index("local coverVeil", start)
    return src[start:end]


def locked_page_src(src: str) -> str:
    start = src.index('if not met then\n\t\theading.Text = "NOT MET"')
    end = src.index("if g.heritage ~= nil", start)
    return src[start:end]


def enforce_src(src: str) -> str:
    return between(src, "-- Pass 62: one companion per party slot", "local function rebuildCards()")


def redraw_src(src: str) -> str:
    return between(src, "local function redraw()", "local function refresh()")


def b_handler_src(src: str) -> str:
    return between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect")


def detail_title_width(view_w: float) -> float:
    panel_w = min(420.0, max(200.0, view_w - 24.0))
    return panel_w - (12 * 2 + 100 + 6)


def detail_inner_w(view_w: float) -> float:
    panel_w = min(420.0, max(200.0, view_w - 24.0))
    return panel_w - 12 * 2 - 4
