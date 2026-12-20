from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

PAIRS = {
    "People.luau": ("projects/hidden-gems-beta/src/server/People.luau", "projects/hidden-gems/Server/People.luau"),
    "TalkBox.luau": ("projects/hidden-gems-beta/src/client/TalkBox.luau", "projects/hidden-gems/Client/TalkBox.luau"),
    "Guidance.luau": ("projects/hidden-gems-beta/src/server/Guidance.luau", "projects/hidden-gems/Server/Guidance.luau"),
    "GuidanceHud.luau": ("projects/hidden-gems-beta/src/client/GuidanceHud.luau", "projects/hidden-gems/Client/GuidanceHud.luau"),
    "NpcTalk.luau": ("projects/hidden-gems-beta/src/server/NpcTalk.luau", "projects/hidden-gems/Server/NpcTalk.luau"),
    "TownFolk.luau": ("projects/hidden-gems-beta/src/server/TownFolk.luau", "projects/hidden-gems/Server/TownFolk.luau"),
}


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def flat(text):
    return re.sub(r"\s+", " ", text)


def people():
    return flat(read(PAIRS["People.luau"][0]))


def talkbox():
    return flat(read(PAIRS["TalkBox.luau"][0]))


def npctalk():
    return flat(read(PAIRS["NpcTalk.luau"][0]))


def usable(line):
    low = line.strip().lower()
    return bool(low) and low not in {"...", "tbd", "todo", "placeholder", "line", "text", "villager", "humanoid"}
