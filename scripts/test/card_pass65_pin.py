"""Shared reads for Card Audit Pass 65: 29 non-mine find spots, nearest prompt, label sync and rejoin."""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CARD_IDS, MAP_CARD_IDS,
    CLIENT, MAP_CLIENT, SERVER, MAP_SERVER, COMP, MAP_COMP, between, roster_rows,
    read, mirror, card_rank_map, roster_rank_letters, family_colours, family_crests,
)
from card_pass54_pin import ABOVE, GROUND, TREE, on_floor, walkable, solid_hits, tree_on_route

TRUTH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindTruth.luau"
MAP_TRUTH = ROOT / "projects" / "hidden-gems" / "Server" / "FindTruth.luau"
GROUND_SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
MAP_GROUND_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS65.md"

NON_MINE = list(ABOVE)
EXPECTED_SPOTS = 29
MEET_RADIUS = 14.0


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS65.md must exist with the pass 65 report")
    return read(REPORT)


def report_girls(doc: str) -> dict[str, str]:
    out = {}
    for line in doc.splitlines():
        m = re.match(r"^- `([a-z0-9_]+)` \| (.+)$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def report_spots(doc: str) -> dict[str, str]:
    out = {}
    start = doc.index("### Non-mine find spots (29)")
    rest = doc[start + len("### Non-mine find spots (29)"):]
    stops = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i != -1]
    if stops:
        rest = rest[:min(stops)]
    for line in rest.splitlines():
        m = re.match(r"^- `([a-z0-9_]+)` \| (.+)$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def report_pairs(doc: str) -> list[str]:
    start = doc.index("### Close pairs within 14 studs (59)")
    rest = doc[start + len("### Close pairs within 14 studs (59)"):]
    stops = [i for i in (rest.find("\n### "), rest.find("\n## ")) if i != -1]
    if stops:
        rest = rest[:min(stops)]
    return [m.group(1) for m in re.finditer(r"(?m)^- (.+)$", rest)]


def fmt_pos(spot: dict) -> str:
    return f"({spot['x']:.1f}, {spot['y']:.1f}, {spot['z']:.1f})"


def geometry_bad() -> list[dict]:
    bad = []
    for s in NON_MINE:
        on = on_floor(s) if s["zone"] != "tree" else True
        walk = walkable(s) if s["zone"] != "tree" else tree_on_route(s)
        hits = solid_hits(s["x"], s["y"], s["z"])
        if not on or not walk or hits:
            bad.append({"id": s["id"], "zone": s["zone"], "pos": fmt_pos(s), "on_floor": on,
                        "walkable": walk, "hits": hits})
    return bad


def close_pairs() -> list[dict]:
    out = []
    for i, a in enumerate(NON_MINE):
        for b in NON_MINE[i + 1:]:
            d = math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"]))
            if d < MEET_RADIUS:
                out.append({
                    "a": a["id"], "b": b["id"], "d": round(d, 2),
                    "pa": fmt_pos(a), "pb": fmt_pos(b), "za": a["zone"], "zb": b["zone"],
                })
    out.sort(key=lambda p: (p["d"], p["a"], p["b"]))
    return out


def pair_line(p: dict) -> str:
    return f"`{p['a']}` {p['za']} {p['pa']} and `{p['b']}` {p['zb']} {p['pb']} are {p['d']:.2f} studs apart"


def watch_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "local function watchFinds()", "-- Pass 78: the find spots")


def take_src(src: str | None = None) -> str:
    src = src if src is not None else read(SERVER)
    return between(src, "function Cards.takeFind(player", "function Cards.setParty(player")


def truth_label_src(src: str | None = None) -> str:
    src = src if src is not None else read(TRUTH)
    return between(src, 'local billboard = Instance.new("BillboardGui")', "label.Parent = billboard")


def rank_source() -> dict[str, str]:
    return roster_rank_letters()


def card_rank_map_from_art() -> dict[str, str]:
    return card_rank_map()
