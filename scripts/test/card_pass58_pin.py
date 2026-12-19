"""Shared reads for Card Audit Pass 58: collection page load, filter chips, pending reveal expiry, party swap and saved party."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import (
    ROOT, ART, MAP_ART, ROSTER,
    CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER,
    read, mirror, between, roster_rows, tier_counts, family_counts,
    grid_metrics, filter_metrics,
)
from card_pass53_pin import saved_src, clean_party, clean_met, STRICT_SAVED, STRICT_PARTY

MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"


def count_families_src(src: str) -> str:
    return between(src, "local function makeFilter(name, label)", 'makeFilter("ALL", "ALL")')


def count_tiers_src(src: str) -> str:
    return between(src, "local function makeTier(name, label)", 'makeTier("ALL", "ALL")')


def grid_src(src: str) -> str:
    return between(src, "function drawPageNow()", "-- ---------------------------------------------------------------- the reveal cinematic")


def announce_src(src: str) -> str:
    return between(src, "local function announceCard(girlId)", "local cinemaToken = 0")


def tap_src(src: str) -> str:
    return between(src, "revealChip.Activated:Connect(function()", "-- Tapping anywhere on the full-screen reveal")


def refresh_src(src: str) -> str:
    return between(src, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")


def end_reveal_src(src: str) -> str:
    return between(src, "local function endReveal()", "playReveal = function(girlId)")
