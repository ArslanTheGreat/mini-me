"""Shared reads for Card Audit Pass 53: meet trigger, unlock, duplicates and persistence."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import (
    ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    read, mirror, between, roster_rows, draw_src, page_src, grid_src, tier_counts, family_counts,
)

ROOT = Path(__file__).resolve().parents[2]
MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"


def zones_from(path: Path) -> dict[str, str]:
    src = read(path)
    block = src[src.index("Roster.zones = {"):]
    block = block[:block.index("\n}\n")]
    return dict(re.findall(r'(\w+) = \{ name = "([^"]+)"', block))


def meet_src(src: str) -> str:
    return between(src, "function Cards.meet(player: Player, girlId: string)", "function Cards.setParty(player: Player, list)")


def saved_src(src: str) -> str:
    return between(src, "local function saved(player)", "local function of(player)")


def snapshot_src(src: str) -> str:
    return between(src, "function Cards.snapshot(player)", "function Cards.state(player)")


def state_src(src: str) -> str:
    return between(src, "function Cards.state(player)", "-- Bond, the real one.")


def watch_src(src: str) -> str:
    return between(src, "local function watchFinds()", "-- Pass 78: the find spots")


def build_src(src: str) -> str:
    return between(src, "local function buildFinds()", "local watcherTicks = 0")


def clean_met(raw: dict, rows: list[dict[str, str]]) -> dict[str, bool]:
    return {r["id"]: raw.get(r["id"]) is True for r in rows}


def clean_party(raw: list, met: dict[str, bool], rows: list[dict[str, str]], starter: str = "mica") -> list[str]:
    known = {r["id"] for r in rows}
    out: list[str] = []
    for item in raw:
        if isinstance(item, str) and item and item in known and item not in out and met.get(item) is True and len(out) < 3:
            out.append(item)
    return out or [starter]


def met_list(met: dict[str, bool], rows: list[dict[str, str]]) -> list[str]:
    return [r["id"] for r in rows if met.get(r["id"]) is True]


DUP_GUARD = "\tif s.met[girlId] == true then\n\t\treturn true\n\tend"
STRICT_SAVED = "met[g.id] = rawMet[g.id] == true"
STRICT_PARTY = "(met == nil or met[id] == true)"
STRICT_SNAP = "if s.met[g.id] == true then\n\t\t\ttable.insert(met, g.id)"
STRICT_STATE = "met = s.met[g.id] == true,"
WATCH_GUARD = "local zone = Roster.zones[f.girl.zone]"
WATCH_COND = "if zone and zone.built and s.met[f.girl.id] ~= true and (root.Position - f.pos).Magnitude < MEET_RADIUS then"
