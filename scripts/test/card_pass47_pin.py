"""Shared reads for Card Audit Pass 47: cards following live game state."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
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
