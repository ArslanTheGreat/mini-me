"""Shared reads for Card Audit Pass 66: close-pair tap chain, no prompt flicker, overlap report and old save."""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    between, roster_rows, read, mirror, NON_MINE, GROUND, TREE, MEET_RADIUS,
    close_pairs, pair_line, fmt_pos, geometry_bad, watch_src, take_src, report_text as report65,
)
from card_pass54_pin import ABOVE, on_floor, walkable, solid_hits, tree_on_route

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS66.md"
EXPECTED_PAIRS = 59
MIN_SPACING = 28.0
EXPECTED_MOVE = 94
SWITCH_MARGIN = 1.5


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS66.md must exist with the pass 66 report")
    return read(REPORT)


def pairs_under(limit: float) -> list[dict]:
    out = []
    for i, a in enumerate(NON_MINE):
        for b in NON_MINE[i + 1:]:
            d = math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"]))
            if d < limit:
                out.append({
                    "a": a["id"], "b": b["id"], "d": round(d, 2),
                    "pa": fmt_pos(a), "pb": fmt_pos(b), "za": a["zone"], "zb": b["zone"],
                })
    out.sort(key=lambda p: (p["d"], p["a"], p["b"]))
    return out


def overlapping() -> list[dict]:
    return close_pairs()


def moving_pairs() -> list[dict]:
    return pairs_under(MIN_SPACING)


def section_lines(doc: str, header: str) -> list[str]:
    start = doc.index(header)
    rest = doc[start + len(header):]
    stops = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i != -1]
    if stops:
        rest = rest[:min(stops)]
    return [m.group(1) for m in re.finditer(r"(?m)^- (.+)$", rest)]


def pair_report_line(p: dict) -> str:
    return f"{pair_line(p)} | {'confusing at 14' if p['d'] < MEET_RADIUS else 'below 28' }"


def spot_by_id() -> dict[str, dict]:
    return {s["id"]: s for s in NON_MINE}


def nearest_for(pos: tuple[float, float, float], met: dict[str, bool]) -> dict | None:
    best, bestD = None, float("inf")
    for s in NON_MINE:
        if met.get(s["id"]) is True:
            continue
        d = math.dist(pos, (s["x"], s["y"], s["z"]))
        if d < MEET_RADIUS and d < bestD:
            best, bestD = s, d
    return best


def sticky_for(pos: tuple[float, float, float], met: dict[str, bool], current_id: str | None,
               margin: float = SWITCH_MARGIN) -> dict | None:
    current, currentD = None, float("inf")
    best, bestD = None, float("inf")
    for s in NON_MINE:
        if met.get(s["id"]) is True:
            continue
        d = math.dist(pos, (s["x"], s["y"], s["z"]))
        if d >= MEET_RADIUS:
            continue
        if s["id"] == current_id:
            current, currentD = s, d
        if d < bestD:
            best, bestD = s, d
    if current is not None and best is not None and current["id"] != best["id"] and bestD + margin >= currentD:
        return current
    return best or current


def saved_model(raw: dict) -> dict:
    met = {g["id"]: bool(raw.get("met", {}).get(g["id"], False)) for g in roster_rows()}
    met["mica"] = True
    party = [gid for gid in raw.get("party", []) if gid in met and met.get(gid) is True]
    if not party:
        party = ["mica"]
    revealed = {g["id"]: bool(raw.get("revealed", {}).get(g["id"], False)) for g in roster_rows()}
    return {"met": met, "party": party, "revealed": revealed}


def watch66_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "local function watchFinds()", "-- Pass 78: the find spots")


def meet_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "function Cards.meet(player: Player, girlId: string)", "function Cards.takeFind(player")


def refresh_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "local function refreshFindPrompt(player)", "function Cards.state(player)")
