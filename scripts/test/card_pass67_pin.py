"""Shared reads for Card Audit Pass 67: margin walk, named take, phone party swap and disconnect save."""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    between, read, mirror, NON_MINE, MEET_RADIUS, SWITCH_MARGIN, spot_by_id,
    nearest_for, sticky_for, saved_model, watch66_src, meet_src, take_src,
    report_text as report66, section_lines, overlapping, moving_pairs,
)
from card_pass54_pin import on_floor, walkable, solid_hits, tree_on_route

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS67.md"
PARTY_MAX = 3
FIRST_FIND_SHARDS = 25
FIRST_FIND_EXP = 3


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS67.md must exist with the pass 67 report")
    return read(REPORT)


def walk_line() -> list[dict]:
    """Walk slowly in 0.05 stud steps from anwe to coby through the 5 stud pair."""
    spots = spot_by_id()
    a, b = spots["anwe"], spots["coby"]
    out = []
    current = None
    met = {"mica": True}
    steps = 100
    for i in range(steps + 1):
        t = i / steps
        pos = (a["x"] + (b["x"] - a["x"]) * t, a["y"], a["z"] + (b["z"] - a["z"]) * t)
        pick = sticky_for(pos, met, current)
        if pick is None:
            out.append({"step": i, "id": None, "flip": False, "pos": pos})
            continue
        flipped = current is not None and pick["id"] != current
        current = pick["id"]
        out.append({"step": i, "id": pick["id"], "flip": flipped, "pos": pos})
    return out


def flips(sequence: list[dict]) -> int:
    return sum(1 for row in sequence if row["flip"])


def party_clean(list_ids: list, met: dict[str, bool], fallback: bool = False) -> list[str]:
    """Model of GirlCards cleanPartyList: valid met roster ids only, unique, max 3."""
    rows = {r["id"] for r in __import__("card_pass66_pin").roster_rows()}
    party, seen = [], set()
    for gid in list_ids:
        if isinstance(gid, str) and gid in rows and met.get(gid) is True and gid not in seen and len(party) < PARTY_MAX:
            seen.add(gid)
            party.append(gid)
    if not party and fallback:
        party = ["mica"]
    return party


def swap_list(current: list[str], new_girl: str, met: dict[str, bool]) -> list[str]:
    """Client page swap: new girl leads, keeps old party up to three, no duplicates."""
    out = [new_girl]
    for gid in current:
        if gid != new_girl and len(out) < PARTY_MAX and met.get(gid) is True:
            out.append(gid)
    return out


def tap_take(prompt_id: str | None, attr_id: str | None, met: dict[str, bool],
             pos: tuple[float, float, float]) -> tuple[bool, str | None]:
    """Model of takeFind: take the id the tap names when she is un-met and in radius."""
    spots = spot_by_id()
    if prompt_id is None or prompt_id not in spots:
        return False, None
    if met.get(prompt_id) is True:
        return False, None
    s = spots[prompt_id]
    if math.dist(pos, (s["x"], s["y"], s["z"])) >= MEET_RADIUS:
        return False, None
    met[prompt_id] = True
    return True, prompt_id


def disconnect_after_take(girl_id: str, start_met: dict[str, bool], party: list[str],
                           revealed: dict[str, bool]) -> dict:
    """Take a find, then persist and clear state as PlayerRemoving does; return saved data."""
    met = dict(start_met)
    wallet = {"shards": 0, "exp": 0}
    reveals = 0
    if met.get(girl_id) is not True:
        met[girl_id] = True
        wallet["shards"] += FIRST_FIND_SHARDS
        wallet["exp"] += FIRST_FIND_EXP
    if revealed.get(girl_id) is not True and met.get(girl_id) is True:
        # meet alone does not reveal; reveal stays only for bond completion
        pass
    saved = {
        "met": dict(met),
        "party": party_clean(party, met, fallback=True),
        "bond": {},
        "revealed": dict(revealed),
        "wallet": dict(wallet),
        "reveals": reveals,
    }
    return saved


def rejoin(saved: dict, girl_id: str) -> dict:
    """Reload the saved data; a re-tap of the already met find pays nothing."""
    met = dict(saved["met"])
    wallet = dict(saved["wallet"])
    if met.get(girl_id) is not True:
        met[girl_id] = True
        wallet["shards"] += FIRST_FIND_SHARDS
        wallet["exp"] += FIRST_FIND_EXP
    return {
        "met": met,
        "party": party_clean(saved["party"], met, fallback=True),
        "wallet": wallet,
        "reveals": saved["reveals"],
    }


def set_party_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "function Cards.setParty(player: Player, list)", "function Cards.setMode")


def player_removing_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "Players.PlayerRemoving:Connect(function(player)", "for _, player in ipairs(Players:GetPlayers())")
