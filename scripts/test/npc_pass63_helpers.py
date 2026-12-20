from pathlib import Path
import hashlib
import json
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

READ_ONLY_NAMES = [
    "HudLayout", "HudButtons", "HudClient", "VillageSnipeHud", "Shop", "Outfitters",
    "FieldBag", "HudNotices", "BagClient", "Config", "GuidanceHud", "WalletHud", "Boot",
]

HUD_LAYOUT_BETA = "projects/hidden-gems-beta/src/shared/HudLayout.luau"
HUD_LAYOUT_MAP = "projects/hidden-gems/Shared/HudLayout.luau"
GUIDANCE_BETA = "projects/hidden-gems-beta/src/client/GuidanceHud.luau"
GUIDANCE_MAP = "projects/hidden-gems/Client/GuidanceHud.luau"
TALKBOX_BETA = "projects/hidden-gems-beta/src/client/TalkBox.luau"
TALKBOX_MAP = "projects/hidden-gems/Client/TalkBox.luau"
MANIFEST = "docs/HUD-READONLY-HASHES.json"
BOARD_BOOFY = "BOARD-BOOFY.md"

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def bytes_of(rel):
    return (ROOT / rel).read_bytes()

def sha256(rel):
    return hashlib.sha256(bytes_of(rel)).hexdigest()

def flat(text):
    return re.sub(r"\s+", " ", text)

def talkbox():
    return flat(read(TALKBOX_BETA))

def guidancehud():
    return flat(read(GUIDANCE_BETA))

def hudlayout():
    return flat(read(HUD_LAYOUT_BETA))

def npctalk():
    return flat(read(PAIRS["NpcTalk.luau"][0]))

def manifest():
    return json.loads(read(MANIFEST))

def read_only_files():
    found = []
    for base in ("projects/hidden-gems-beta", "projects/hidden-gems"):
        for path in (ROOT / base).rglob("*.luau"):
            if path.stem in READ_ONLY_NAMES:
                found.append(path.relative_to(ROOT).as_posix())
    return sorted(found)

def publish_rect(w):
    guide_w = min(566, max(180, w - 24))
    card_left = w - 12 - 72
    card_room = card_left - 12 - 6
    if card_room >= 180:
        guide_w = min(guide_w, card_room)
    bw = min(420, max(240, guide_w - 24))
    return ((w - bw) / 2, 64, bw, 30)

def crosses(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]

def fit_model(w, h, r, banner):
    guide = None
    # guide panel and chrome are deliberately conservative; the banner check is what pass 63 proves
    if not crosses(r, banner):
        return r
    candidates = [
        (r[0], banner[1] + banner[3] + 8, r[2], r[3]),
        (r[0], banner[1] - 8 - r[3], r[2], r[3]),
    ]
    for c in candidates:
        inside = c[0] >= 12 and c[1] >= 12 and c[0] + c[2] <= w - 12 and c[1] + c[3] <= h - 12
        if inside and not crosses(c, banner):
            return c
    return None

def guard_changed(digests, recorded, modified=None):
    live = dict(digests)
    if modified:
        live.update(modified)
    return sorted(path for path, digest in recorded.items() if live.get(path) != digest)
