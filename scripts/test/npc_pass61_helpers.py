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


def talkbox_raw():
    return read(PAIRS["TalkBox.luau"][0])


def npctalk_raw():
    return read(PAIRS["NpcTalk.luau"][0])


def edge_cycle(distances, base=10.0, margin=0.75):
    inside = False
    opened = False
    shows = 0
    clears = 0
    states = []
    for d in distances:
        if d <= base:
            inside = True
            if not opened:
                opened = True
                shows += 1
            states.append("inside")
        elif inside and d <= base + margin:
            states.append("band")
        else:
            if inside or opened:
                clears += 1
            inside = False
            opened = False
            states.append("outside")
    return shows, clears, states
