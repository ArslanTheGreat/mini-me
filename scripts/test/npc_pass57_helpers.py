"""NPC audit pass 57 helpers: card-page prompt gate, same-key prompt gate, Guidance hint queue and blocked look-at (TEST ONLY)."""
from __future__ import annotations
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def pair(kind: str):
    if kind == "TalkBox": return BETA / "client/TalkBox.luau", MAP / "Client/TalkBox.luau"
    if kind == "Guidance": return BETA / "server/Guidance.luau", MAP / "Server/Guidance.luau"
    if kind == "GuidanceHud": return BETA / "client/GuidanceHud.luau", MAP / "Client/GuidanceHud.luau"
    if kind == "People": return BETA / "server/People.luau", MAP / "Server/People.luau"
    if kind == "TownFolk": return BETA / "server/TownFolk.luau", MAP / "Server/TownFolk.luau"
    raise AssertionError(kind)
def block(s: str, start: str, end: str) -> str:
    a=s.index(start); b=s.index(end,a); return s[a:b]
