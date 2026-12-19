"""Shared reads for Card Audit Pass 49: phone readability of the card face and detail page."""

from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(case, a: Path, b: Path) -> None:
    case.assertEqual(read(a), read(b), f"{a.name} differs from map copy {b.name}")


def roster_rows() -> list[dict[str, str]]:
    src = read(ROSTER)
    block = src[src.index("local ROWS") : src.index("Roster.all")]
    rows = []
    keys = ("id", "name", "family", "rarity", "role", "ability", "hair", "skin", "cloth", "style", "zone", "slot")
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith('{ "'):
            continue
        values = re.findall(r'"([^"]*)"|(\d+)', line)
        flat = [a or b for a, b in values]
        if len(flat) < 12:
            continue
        rows.append(dict(zip(keys, flat)))
    return rows


def text_width(text: str, size: float, bold: bool = False) -> float:
    """Conservative BuilderSans advance estimate."""
    units = 0.0
    for ch in text:
        if ch in " ilI1.,'|:;!":
            units += 3.1
        elif ch in "mwMW@":
            units += 8.8
        elif ch.isupper():
            units += 7.0
        elif ch in " -":
            units += 3.4
        else:
            units += 5.6
    return units * size / 12.0 * (1.06 if bold else 1.0)


def line_size(src: str) -> int:
    m = re.search(r"CardArt\.LINE_SIZE = (\d+)", src)
    return int(m.group(1)) if m else 0


def rect(src: str, name: str) -> tuple[float, float, float, float]:
    m = re.search(rf"CardArt\.{name} = \{{ x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}}", src)
    if not m:
        return (0.0, 0.0, 0.0, 0.0)
    return tuple(float(v) for v in m.groups())


def face_rows(src: str) -> dict[str, tuple[float, float, float, float]]:
    rows = {}
    start = src.index("CardArt.FACE_ROWS = {")
    block = src[start : src.index("\n}\n", start)]
    for m in re.finditer(r'\{ name = "(\w+)", x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}', block):
        rows[m.group(1)] = tuple(float(v) for v in m.groups()[1:])
    return rows


def grid_cell(view_w: int) -> int:
    grid_w = max(1, view_w - 24 - 6)
    cols = max(2, min(8, (grid_w + 6) // 176))
    return max(132, min(220, (grid_w - 6 * (cols - 1)) // cols))


def page_metrics(view_w: int) -> tuple[float, float]:
    page_w = float(view_w - 24 - 28)
    page_h = float(min(360, max(280, math.floor(page_w * 0.85))))
    return page_w, page_h


def rank_colours(src: str) -> dict[str, tuple[int, int, int]]:
    out = {}
    start = src.index("local RANK = {")
    block = src[start : src.index("\n}\n", start)]
    for m in re.finditer(r"(\w+) = \{ rank = \"[^\"]+\", colour = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", block):
        out[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
    return out


def luminance(rgb: tuple[int, int, int]) -> float:
    def f(v: int) -> float:
        c = v / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2])


def contrast(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def blend(fg: tuple[int, int, int], bg: tuple[int, int, int], alpha: float) -> tuple[int, int, int]:
    return tuple(round(fg[i] * alpha + bg[i] * (1.0 - alpha)) for i in range(3))


def tint(colour: tuple[int, int, int], other: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return tuple(round(colour[i] + (other[i] - colour[i]) * t) for i in range(3))


def fit_reference(value: str, limit: int, width: float, size: float, bold: bool) -> str:
    """Reference for CardArt.fitFaceText: cap by characters, then fit the row width, with '...'."""
    cut = value[:limit]
    if len(cut) == len(value) and text_width(cut, size, bold) <= width + 0.5:
        return cut
    for n in range(len(cut), 0, -1):
        candidate = value[:n] + "..."
        if text_width(candidate, size, bold) <= width + 0.5:
            return candidate
    return "..."
