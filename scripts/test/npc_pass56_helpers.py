"""NPC audit pass 56 helpers: shared talk holds, zone unload cleanup, ride-safe hint and occupied spot (TEST ONLY)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def pair(kind: str) -> tuple[Path, Path]:
    if kind == "People":
        return BETA / "server/People.luau", MAP / "Server/People.luau"
    if kind == "TownFolk":
        return BETA / "server/TownFolk.luau", MAP / "Server/TownFolk.luau"
    if kind == "NpcTalk":
        return BETA / "server/NpcTalk.luau", MAP / "Server/NpcTalk.luau"
    if kind == "Guidance":
        return BETA / "server/Guidance.luau", MAP / "Server/Guidance.luau"
    if kind == "TalkBox":
        return BETA / "client/TalkBox.luau", MAP / "Client/TalkBox.luau"
    raise AssertionError(kind)


def section(s: str, start: str, end: str) -> str:
    a = s.index(start)
    b = s.index(end, a)
    return s[a:b]
