"""Shared reads for Card Audit Pass 52: zone hints, locked detail and Complete marker."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import contrast, blend, text_width
from card_pass51_pin import (
    ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, SERVER, read, mirror, between,
    roster_rows, draw_src, page_src, grid_src, count_tiers, count_families, tier_counts, family_counts,
)

ROOT = Path(__file__).resolve().parents[2]
MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"

COMPLETE_LINE = (
    'countLabel:SetAttribute("Complete", '
    'total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)'
)


def zones_from(path: Path) -> dict[str, str]:
    src = read(path)
    block = src[src.index("Roster.zones = {"):]
    block = block[:block.index("\n}\n")]
    return dict(re.findall(r'(\w+) = \{ name = "([^"]+)"', block))


def beta_zones() -> dict[str, str]:
    return zones_from(ROSTER)


def map_zones() -> dict[str, str]:
    return zones_from(MAP_ROSTER)


def zone_hints() -> dict[str, str]:
    zones = beta_zones()
    rows = roster_rows()
    return {r["zone"]: zones[r["zone"]] for r in rows}


def detail_sentence_ok(art: str) -> bool:
    page = page_src(art)
    return "sentence.Text = lockedZone" in page


def complete_ok(client: str) -> bool:
    return COMPLETE_LINE in grid_src(client)


def complete_marker(met_count: int, total: int, visible_met: int, visible_total: int) -> bool:
    return total > 0 and met_count == total and visible_total > 0 and visible_met == visible_total
