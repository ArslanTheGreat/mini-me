"""Shared helpers for card audit pass 42 guard rounds (TEST ONLY)."""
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


def num(src: str, name: str) -> float:
    match = re.search(rf"(?:local\s+|CardArt\.){re.escape(name)}\s*=\s*([-0-9.]+)", src)
    if not match:
        raise AssertionError(f"{name} is missing")
    return float(match.group(1))


def rect(src: str, name: str, prefix: str = "CardArt.") -> tuple[float, float, float, float]:
    match = re.search(
        rf"{re.escape(prefix)}{re.escape(name)}\s*=\s*\{{ x = ([-0-9.]+), y = ([-0-9.]+), w = ([-0-9.]+), h = ([-0-9.]+) \}}",
        src,
    )
    if not match:
        raise AssertionError(f"{prefix}{name} is missing")
    return tuple(float(v) for v in match.groups())  # type: ignore[return-value]


def offsets(src: str) -> list[tuple[float, float, float]]:
    block = re.search(r"local OFFSETS = \{\n(.*?)\n\}", src, re.S)
    if not block:
        raise AssertionError("OFFSETS is missing")
    rows = re.findall(r"CFrame\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block.group(1))
    if len(rows) != 3:
        raise AssertionError("expected three OFFSETS rows")
    return [tuple(float(v) for v in row) for row in rows]


def projected_rect(offset: tuple[float, float, float], view_w: float, view_h: float,
                   camera_depth: float = 20.0, card_scale: float = 4.0) -> tuple[float, float, float, float]:
    focal = (view_h / 2.0) / math.tan(math.radians(35.0))
    depth = camera_depth - offset[2]
    width = focal * card_scale / depth
    height = focal * (card_scale * 200.0 / 132.0) / depth
    cx = view_w / 2.0 + focal * offset[0] / depth
    cy = view_h / 2.0 + focal * (1.5 - offset[1]) / depth
    return (cx - width / 2.0, cy - height / 2.0, cx + width / 2.0, cy + height / 2.0)


def overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float],
            gap: float = 0.0) -> bool:
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def inside(inner: tuple[float, float, float, float], outer: tuple[float, float, float, float],
           tolerance: float = 0.01) -> bool:
    return (inner[0] >= outer[0] - tolerance and inner[1] >= outer[1] - tolerance
            and inner[2] <= outer[2] + tolerance and inner[3] <= outer[3] + tolerance)


def detail_metrics(src: str, view_w: float, view_h: float) -> dict[str, float]:
    max_w = num(src, "DETAIL_MAX_W")
    max_h = num(src, "DETAIL_MAX_H")
    margin = num(src, "DETAIL_MARGIN")
    pad = num(src, "DETAIL_PAD")
    header = num(src, "DETAIL_HEADER_H")
    gap = num(src, "DETAIL_GAP")
    card_max = num(src, "DETAIL_CARD_MAX")
    page_min = num(src, "DETAIL_PAGE_MIN")
    page_max = num(src, "DETAIL_PAGE_MAX")
    card_w = 132.0
    card_h = 200.0
    panel_w = min(max_w, max(200.0, view_w - margin * 2.0))
    panel_h = max(160.0, min(max_h, view_h - margin * 2.0))
    inner_w = panel_w - pad * 2.0 - 4.0
    cw = max(card_w, min(card_max, float(math.floor(inner_w * 0.62))))
    ch = float(math.floor(cw * card_h / card_w + 0.5))
    page_h = min(page_max, max(page_min, float(math.floor(inner_w * 0.85))))
    page_y = pad + ch + gap
    content_h = page_y + page_h + pad
    max_scroll = max(0.0, content_h - (panel_h - header))
    return {
        "panelW": panel_w, "panelH": panel_h, "innerW": inner_w, "cardW": cw, "cardH": ch,
        "pageH": page_h, "pageY": page_y, "contentH": content_h, "maxScroll": max_scroll,
        "header": header, "pad": pad,
    }


def talk_box(view_w: float, view_h: float) -> tuple[float, float, float, float]:
    w = min(340.0, view_w - 24.0)
    x = (view_w - w) / 2.0
    bar_y = view_h - 6.0 - 44.0
    y = bar_y - 8.0 - 110.0
    return (x, y, x + w, y + 110.0)
