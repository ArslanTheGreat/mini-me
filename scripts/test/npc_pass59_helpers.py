"""NPC audit pass 59 helpers: fair facing turns, quick E press hold, zone hint queue and death/respawn talk cleanup (TEST ONLY)."""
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
    if kind == "NpcTalk": return BETA / "server/NpcTalk.luau", MAP / "Server/NpcTalk.luau"
    if kind == "TownFolk": return BETA / "server/TownFolk.luau", MAP / "Server/TownFolk.luau"
    raise AssertionError(kind)
