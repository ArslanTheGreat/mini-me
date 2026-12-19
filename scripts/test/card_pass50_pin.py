"""Shared reads for Card Audit Pass 50: floating companion placement and server card state."""

from __future__ import annotations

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
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP_SERVER = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def mirror(case, a: Path, b: Path) -> None:
    case.assertEqual(read(a), read(b), f"{a.name} differs from map copy {b.name}")


def between(src: str, start: str, end: str) -> str:
    return src[src.index(start) : src.index(end)]


def offsets(src: str) -> dict[int, tuple[float, float, float]]:
    block = between(src, "local OFFSETS = {", "local PHONE_OFFSET_X")
    rows = {}
    for m in re.finditer(r"\[(\d+)\] = CFrame\.new\(([0-9.-]+), ([0-9.-]+), ([0-9.-]+)\)", block):
        rows[int(m.group(1))] = tuple(float(m.group(i)) for i in (2, 3, 4))
    return rows


def card_height(src: str) -> float:
    w = float(re.search(r"local CARD_W_SCALE = ([0-9.]+)", src).group(1))
    return w * 200.0 / 132.0
