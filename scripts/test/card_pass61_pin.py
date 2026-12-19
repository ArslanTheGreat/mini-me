"""Shared reads for Card Audit Pass 61: phone double tap, narrow filter row, drag cooldown and talk prompt close."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import (
    ROOT, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between,
    open_page_src, close_page_src,
)
from card_pass46_pin import filter_metrics, text_width, roster_rows


def touch_tracker_src(src: str) -> str:
    return between(src, "local TOUCH_DRAG_PX = 12", "local function addClosePad")


def card_tap_src(src: str) -> str:
    return between(src, "local CARD_TAP_DEBOUNCE = 0.45", "-- Pass 61: close the talk prompt")


def talk_close_src(src: str) -> str:
    return between(src, "local function closeTalkPrompt(): boolean", "local function addClosePad")


def layout_src(src: str) -> str:
    return between(src, "local function layoutFilters()", "local boundCamera = nil")


def met_grid_handler_src(src: str) -> str:
    return between(src, "if girl.met and girl.id ~= nil", "if not girl.met and girl.id ~= nil")


def locked_grid_handler_src(src: str) -> str:
    start = src.index("if not girl.met and girl.id ~= nil")
    end = src.index("clampCollectionScroll()", start)
    return src[start:end]


def edge_handler_src(src: str) -> str:
    start = src.index("button.Activated:Connect(function()")
    return src[start:src.index("table.insert(edgeCards, slot)", start)]
