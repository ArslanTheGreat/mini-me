"""Shared reads for Card Audit Pass 59: find claims, duplicate finds, save shapes, first-find award and mine plinth names/ranks."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import (
    ROOT, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER, read, mirror, between,
    saved_src, tap_src, roster_rows,
)

TRUTH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindTruth.luau"
MAP_TRUTH = ROOT / "projects" / "hidden-gems" / "Server" / "FindTruth.luau"

RANK_BY_RARITY = {"Prism": "S", "Radiant": "A", "Lustrous": "B", "Polished": "C", "Rough": "D"}


def meet_src(src: str) -> str:
    return between(src, "function Cards.meet(player: Player, girlId: string)", "function Cards.setParty(player: Player, list)")


def award_src(src: str) -> str:
    return between(src, "-- Pass 59: first find pays Shards and EXP through the Wallet once.", "function Cards.meet(player: Player, girlId: string)")


def normalizer_src(src: str) -> str:
    return between(src, "local function knownCardId(id)", "local function orderedListIds(list)")


def truth_report_src(src: str) -> str:
    return between(src, "local function report(label, mod)", "function Truth.start()")


def girl_rank(rows: list[dict[str, str]], girl_id: str) -> str:
    for row in rows:
        if row["id"] == girl_id:
            return RANK_BY_RARITY[row["rarity"]]
    raise KeyError(girl_id)


CAVE_EXPECTED = {
    "ysolde": ("Ysolde Fen", "A"),
    "corin": ("Corin Slate", "A"),
    "rook": ("Rook Halloway", "B"),
    "fen": ("Fen Marlowe", "C"),
    "nan": ("Nan Sill", "D"),
    "tobit": ("Tobit Rye", "D"),
    "wren": ("Wren Stub", "D"),
    "bree": ("Bree Odam", "D"),
}

DEEP_EXPECTED = {
    "sable": ("Sable Vane", "S"),
    "ines": ("Ines Marrow", "A"),
    "tamsin": ("Tamsin Vell", "B"),
    "odile": ("Odile Nett", "C"),
    "elska": ("Elska Dimm", "D"),
    "lyn": ("Lyn Sallow", "D"),
}
