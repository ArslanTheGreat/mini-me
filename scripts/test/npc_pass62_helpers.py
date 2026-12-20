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
    "HudLayout.luau": ("projects/hidden-gems-beta/src/shared/HudLayout.luau", "projects/hidden-gems/Shared/HudLayout.luau"),
}

TARGETS = ("TalkBox.luau", "GuidanceHud.luau", "NpcTalk.luau", "HudLayout.luau")


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def flat(text):
    return re.sub(r"\s+", " ", text)


def talkbox():
    return flat(read(PAIRS["TalkBox.luau"][0]))


def talkbox_raw():
    return read(PAIRS["TalkBox.luau"][0])


def npctalk():
    return flat(read(PAIRS["NpcTalk.luau"][0]))


def guidancehud():
    return flat(read(PAIRS["GuidanceHud.luau"][0]))


def hudlayout():
    return flat(read(PAIRS["HudLayout.luau"][0]))


def hold_cycle(repeats, held=True, released=True):
    down = held
    held_set = set()
    enabled = True
    opens = 0
    closes = 0
    prompt_enabled_history = []
    for _ in range(repeats):
        if down and enabled:
            opens += 1
            held_set.add("talk")
            enabled = False
        prompt_enabled_history.append(enabled)
    if released:
        down = False
        held_set -= {"talk"}
        enabled = True
    return opens, closes, enabled, len(held_set) == 0


def hint_banner_rect(w):
    guide_w = min(566, max(180, w - 24))
    card_left = w - 12 - 72
    card_room = card_left - 12 - 6
    if card_room >= 180:
        guide_w = min(guide_w, card_room)
    bw = min(420, max(240, guide_w - 24))
    return ((w - bw) / 2, 64, bw, 30)


def crosses(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def ride_after_bump(mid):
    snap = {"HG_Ride": "bike", "HG_RideSpeed": 34, "HG_RideBlocked": False, "HG_Gliding": False}
    live = dict(snap)
    if mid:
        live.update({"HG_RideSpeed": 0, "HG_RideBlocked": True, "HG_Gliding": True})
    # restore only changed keys from the snapshot kept at talk open
    for k, v in snap.items():
        if live[k] != v:
            live[k] = v
    return live == snap and live["HG_Ride"] == "bike" and live["HG_RideSpeed"] == 34


def replacement_cycle(players):
    holds = {"old": {p: 25.0 for p in players}}
    last = {p: "old" for p in players}
    for p in players:
        holds["old"].pop(p, None)
        last.pop(p, None)
    if not holds["old"]:
        holds.pop("old", None)
    new_model = "new"
    last[players[0]] = new_model
    holds.setdefault(new_model, {})[players[0]] = 25.0
    return holds, last
