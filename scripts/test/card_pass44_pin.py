"""Shared helpers for card audit pass 44 guard rounds (TEST ONLY)."""
from __future__ import annotations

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
