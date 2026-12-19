"""NPC audit pass 54 helpers: prompt switch, walk-away close, Sedge hint and look targets (TEST ONLY)."""
from __future__ import annotations

import math
import re
from pathlib import Path

from scripts.test import card_pass54_pin as C
from scripts.test import npc_pass53_helpers as P53

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def pair(kind: str) -> tuple[Path, Path]:
    if kind == "NpcTalk":
        return BETA / "server/NpcTalk.luau", MAP / "Server/NpcTalk.luau"
    if kind == "TalkBox":
        return BETA / "client/TalkBox.luau", MAP / "Client/TalkBox.luau"
    if kind == "Guidance":
        return BETA / "server/Guidance.luau", MAP / "Server/Guidance.luau"
    if kind == "TownFolk":
        return BETA / "server/TownFolk.luau", MAP / "Server/TownFolk.luau"
    if kind == "DeepWell":
        return BETA / "server/DeepWell.luau", MAP / "Server/DeepWell.luau"
    raise AssertionError(kind)


def looks() -> dict[str, dict[str, int]]:
    rows, _ = P53.folk(BETA / "server/TownFolk.luau")
    return rows


def row_center(zone: str) -> tuple[float, float]:
    row = [s for s in C.spots() if s["zone"] == zone]
    return sum(s["x"] for s in row) / len(row), sum(s["z"] for s in row) / len(row)


def facing(ident: str, px: float, pz: float) -> float:
    r = looks()[ident]
    dx, dz = r["look_x"] - r["x"], r["look_z"] - r["z"]
    vx, vz = px - r["x"], pz - r["z"]
    dl, dv = math.hypot(dx, dz), math.hypot(vx, vz)
    if dl == 0 or dv == 0:
        return -2.0
    return (dx * vx + dz * vz) / (dl * dv)
