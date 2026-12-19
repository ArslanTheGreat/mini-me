"""Shared reads for Card Audit Pass 60: page open under events, reveal queue, B during reveal and party-swap detail cleanup."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import (
    ROOT, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between,
    roster_rows, tier_counts,
)
from card_pass59_pin import meet_src, truth_report_src


def open_page_src(src: str) -> str:
    return between(src, "local function openPage()", "local function reflowVisibleDetail()")


def close_page_src(src: str) -> str:
    return between(src, "closePage = function()", "local function openPage()")


def end_reveal_src(src: str) -> str:
    return between(src, "local function endReveal()", "playReveal = function(girlId)")


def refresh_src(src: str) -> str:
    return between(src, "function refreshAllNow()", "local function resetCollectionScroll()")


def b_handler_src(src: str) -> str:
    return between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect")


def reveal_overlay_src(src: str) -> str:
    return between(src, "local function revealOverlayOpen(): boolean", "local function cardsVisible()")


def sanitize_src(src: str) -> str:
    return between(src, "local function sanitizeState()", "local function girlById(id)")


def edge_src(src: str) -> str:
    return between(src, "local function drawEdge()", "local function makeTier")


def filter_styles_src(src: str) -> str:
    return between(src, "local function refreshFilterStyles()", "local scroll = Instance.new")
