"""Shared helpers for card audit pass 43 guard rounds (TEST ONLY)."""
from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
ART = BETA / "src" / "shared" / "CardArt.luau"
MAP_ART = MAP / "Shared" / "CardArt.luau"
CARDS = BETA / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = MAP / "Client" / "GirlCardsClient.luau"
COMP = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = MAP / "Client" / "GirlCompanions.luau"
SERVER = BETA / "src" / "server" / "GirlCards.luau"
MAP_SERVER = MAP / "Server" / "GirlCards.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(test, beta: Path, mapped: Path) -> None:
    test.assertEqual(read(beta), read(mapped), "%s and %s must stay byte-identical" % (beta, mapped))


def face_rows(src: str) -> list[dict[str, float | str]]:
    block = re.search(r"CardArt\.FACE_ROWS = \{(.*?)\n\}", src, re.S)
    if not block:
        raise AssertionError("CardArt.FACE_ROWS is missing")
    rows = []
    for match in re.finditer(
        r'\{ name = "([^"]+)", x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}',
        block.group(1),
    ):
        rows.append({
            "name": match.group(1),
            "x": float(match.group(2)),
            "y": float(match.group(3)),
            "w": float(match.group(4)),
            "h": float(match.group(5)),
        })
    if len(rows) < 7:
        raise AssertionError("expected seven face rows, got %d" % len(rows))
    return rows


def hero_stats(src: str) -> tuple[float, float, float, float]:
    match = re.search(r"CardArt\.HERO_STATS = \{ x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}", src)
    if not match:
        raise AssertionError("CardArt.HERO_STATS is missing")
    return tuple(float(v) for v in match.groups())  # type: ignore[return-value]


def detail_metrics(view_w: float, view_h: float) -> dict[str, float]:
    max_w, max_h, margin, pad, header = 420.0, 700.0, 12.0, 12.0, 36.0
    card_w_min = 132.0
    card_h_ratio = 200.0 / 132.0
    page_min, page_max, gap, card_max = 280.0, 360.0, 8.0, 260.0
    if view_w != view_w or view_w < 1 or view_w == math.inf:
        view_w = 320.0
    if view_h != view_h or view_h < 1 or view_h == math.inf:
        view_h = 480.0
    panel_w = min(max_w, max(200.0, view_w - margin * 2))
    panel_h = max(160.0, min(max_h, view_h - margin * 2))
    inner_w = panel_w - pad * 2 - 4
    card_w = max(card_w_min, min(card_max, math.floor(inner_w * 0.62)))
    max_card_w = max(card_w_min, min(card_max, inner_w))
    card_w = max(card_w_min, min(max_card_w, card_w))
    card_h = math.floor(card_w * card_h_ratio + 0.5)
    page_h = min(page_max, max(page_min, math.floor(inner_w * 0.85)))
    page_y = pad + card_h + gap
    content_h = page_y + page_h + pad
    max_scroll = max(0.0, content_h - (panel_h - header))
    return {
        "panelW": panel_w, "panelH": panel_h, "innerW": inner_w,
        "maxCardW": max_card_w, "cardW": card_w, "cardH": card_h,
        "cardX": max(0.0, math.floor((inner_w - card_w) / 2)), "cardY": pad,
        "pageH": page_h, "pageY": page_y, "contentH": content_h,
        "maxScroll": max_scroll,
    }
