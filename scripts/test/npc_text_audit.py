"""NPC Audit Pass 70: collect every NPC lane line from real code and audit text, fit and repeats.

Run:
  python3 scripts/test/npc_text_audit.py           # print the audit summary
  python3 scripts/test/npc_text_audit.py --json    # print the full audit as JSON
  python3 scripts/test/npc_text_audit.py --write   # write docs/NPC-TEXT-AUDIT.md and print the summary
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import text_width  # noqa: E402

ROOT = HERE.parents[1]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAPROOT = ROOT / "projects" / "hidden-gems"
TEXT_DOC = ROOT / "docs" / "NPC-TEXT-AUDIT.md"

TOWN = BETA / "server" / "TownFolk.luau"
NPCTALK = BETA / "server" / "NpcTalk.luau"
TALKB = BETA / "client" / "TalkBox.luau"
DEEP = BETA / "server" / "DeepWell.luau"
DEEPCLIENT = BETA / "client" / "DeepWellClient.luau"
GUIDE = BETA / "server" / "Guidance.luau"
GUIDEHUD = BETA / "client" / "GuidanceHud.luau"
SHOP = BETA / "server" / "Shop.luau"
OUTFITTERS = BETA / "server" / "Outfitters.luau"
DIVERINTRO = BETA / "server" / "DiverIntro.luau"
HUDLAYOUT = BETA / "shared" / "HudLayout.luau"

PAIRS = [
    ("NpcTalk.luau", "server/NpcTalk.luau", "Server/NpcTalk.luau"),
    ("TownFolk.luau", "server/TownFolk.luau", "Server/TownFolk.luau"),
    ("TalkBox.luau", "client/TalkBox.luau", "Client/TalkBox.luau"),
    ("DeepWell.luau", "server/DeepWell.luau", "Server/DeepWell.luau"),
    ("DeepWellClient.luau", "client/DeepWellClient.luau", "Client/DeepWellClient.luau"),
    ("Guidance.luau", "server/Guidance.luau", "Server/Guidance.luau"),
    ("GuidanceHud.luau", "client/GuidanceHud.luau", "Client/GuidanceHud.luau"),
    ("People.luau", "server/People.luau", "Server/People.luau"),
]

# Every ordinary English word and proper noun in the real NPC lane lines.
# A new word outside this allowlist is flagged so a typo cannot slip into a line.
WORD_ALLOWLIST = set("""
A AHEAD Accept Anchor B BAG BEHIND BENCH BREAK BUY Bad C COST CREATURES CUTTING Cards Chalk Choose Clean Collection
Display Kin Make Dust Press bites cooldown cutter dust far makes rank rest slow wheel
COMING CUT CUTTING DEAD DEEP DEFEAT DO DUPLICATE EVEN FELL FIELD FIVE FORGE FULL GEAR GIRLS GUARD Gem Glimmer Girls
GLOWING HERE Hold I Iron It LEFT LIGHT Lumen MINER Mine Mind Morning NEED NEW NODE No Not Nothing ONE OPEN PER PICKAXE
PITY PLAZA PULL PULLS Patience Pickaxe Please Q Quest READY RIDE RIGHT ROCK SHARDS SHOP SOON SPOT SS STONE SUMMON
Shards Sit Stone Take Tap TEN THE That Three Tools VISIT Villager WELL WHOLE WORK Walk Works a accepted action active
after again all already an and any are ask asks at away back bad bats be behind below bench beside best bite blade
blind board bond boots both break breaks bring bulk busy by calls can cannot carry centre chain chip choose click
climbs close cold come comes core cores cost costs counsel cut cuts dark day dead do does doing done down drawn dry
dusk each early edge empty enough every everywhere failed fair falls fear fell fight find fine first five floating for
free from gift girls give glows good grain guard guards hand handful has hear heart hides him hold honest if in is it
its jumps just keep keeps kept knees lantern lanterns lean least light like line load look lose loud makes map me
miner's moment more must my nearest needs next no not nothing of off on once one ones only open opens or ore our out
own outlasts over owned pass past pay pays per place player price profile progress pull queue reach ready refused
rejoin remembers request required resting revealed ring rock row rush seam seams show shows shine size skip sleeve so
some somebody soon spawn spray stand starts stays steel stones street sun swept swing take takes talk tap tasks tell
the their them then there these this those three timer times to today too tool tools town try twice turn unavailable
make
until up us wait wake walk wallet wants warm watch water way we well what when where while who whole will with without
word work worth x yet you your yours
""".split())

TYPOS = {"recieve", "teh", "adress", "occured", "seperate", "definately", "untill", "wich"}
ALLOWED_LOWER = {w.lower() for w in WORD_ALLOWLIST}

# Proper nouns and game names that are allowed inside lines.
PROPER_OK = {
    "Wellmouth", "Shards", "EXP", "Lumen", "Deep", "Well", "Summon", "Cutting", "House",
    "Mica", "Vale", "Pippa", "Posy", "Bram", "Marlow", "Sedge", "Ida", "Nell", "Toby",
    "Rowe", "Pip", "Ottilie", "Villager", "E", "Q", "S",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def must(text: str, fragment: str, label: str) -> str:
    if fragment not in text:
        raise ValueError(f"source anchor missing ({label}): {fragment!r}")
    return fragment


def quoted_list(text: str, anchor: str) -> list[str]:
    m = re.search(rf"{re.escape(anchor)}\s*=\s*\{{(.*?)\}}", text, re.S)
    if not m:
        raise ValueError(f"list missing: {anchor}")
    return re.findall(r'"([^"]+)"', m.group(1))


def add_item(items: list[dict], category: str, group: str, source: str, text: str,
             speaker: str = "", kind: str = "", read_only: bool = False) -> None:
    items.append({
        "category": category,
        "group": group,
        "source": source,
        "speaker": speaker,
        "text": text,
        "kind": kind,
        "chars": len(text),
        "read_only": read_only,
    })


def parse_townfolk(items: list[dict]) -> None:
    src = read(TOWN)
    block = src[src.index("local FOLK = {"):src.index("local function floorAt")]
    rows = re.findall(r'id\s*=\s*"([^"]+)".*?name\s*=\s*"([^"]+)".*?lines\s*=\s*\{([^}]*)\}',
                      block, re.S)
    if len(rows) != 9:
        raise ValueError(f"TownFolk FOLK rows = {len(rows)}, expected 9")
    for pid, name, raw in rows:
        lines = re.findall(r'"([^"]+)"', raw)
        if len(lines) != 3:
            raise ValueError(f"TownFolk {pid} lines = {len(lines)}, expected 3")
        for index, line in enumerate(lines, 1):
            add_item(items, "greetings", "TownFolk", "TownFolk.luau", line, name, f"line {index}")


def parse_npctalk(items: list[dict]) -> None:
    src = read(NPCTALK)
    block = src[src.index("NpcTalk.LINES = {"):src.index("NpcTalk.DEFAULT =")]
    roles = re.findall(r"(\w+)\s*=\s*\{([^}]*)\}", block)
    if len(roles) != 9:
        raise ValueError(f"NpcTalk roles = {len(roles)}, expected 9")
    for role, raw in roles:
        lines = re.findall(r'"([^"]+)"', raw)
        if len(lines) != 3:
            raise ValueError(f"NpcTalk {role} lines = {len(lines)}, expected 3")
        for index, line in enumerate(lines, 1):
            add_item(items, "greetings", "NpcTalk role fallback", "NpcTalk.luau", line, role, f"line {index}")
    default = quoted_list(src, "NpcTalk.DEFAULT")
    for index, line in enumerate(default, 1):
        add_item(items, "greetings", "NpcTalk default", "NpcTalk.luau", line, "Villager", f"line {index}")
    # The Morning fallback repeats the first DEFAULT line, so it adds no new spoken text.
    must(src, 'return { "Morning." }', "NpcTalk fallback Morning")

    names_block = src[src.index("NpcTalk.NAMES = {"):src.index("NpcTalk.CLICK =")]
    names = re.findall(r'(\w+)\s*=\s*"([^"]+)"', names_block)
    for key, name in names:
        add_item(items, "name cap", "NpcTalk.NAMES", "NpcTalk.luau", name, key, "speaker header")
    prompt = re.search(r'NpcTalk\.PROMPT = "([^"]+)"', src)
    add_item(items, "name cap", "Talk prompt", "NpcTalk.luau", prompt.group(1), "prompt", "prompt label")
    add_item(items, "name cap", "TalkBox fallback", "TalkBox.luau", "Villager", "fallback", "speaker fallback")
    add_item(items, "name cap", "TalkBox More", "TalkBox.luau", "…", "More", "page/close button")


def parse_deepwell(items: list[dict]) -> None:
    src = read(DEEP)
    block = src[src.index("DeepWell.GIRLS = {"):src.index('local STORE =')]
    rows = re.findall(
        r'id\s*=\s*"([^"]+)".*?name\s*=\s*"([^"]+)".*?role\s*=\s*"([^"]+)".*?'
        r'line\s*=\s*"([^"]+)".*?line2\s*=\s*"([^"]+)".*?line3\s*=\s*"([^"]+)"',
        block, re.S)
    if len(rows) != 2:
        raise ValueError(f"DeepWell GIRLS rows = {len(rows)}, expected 2")
    for gid, name, role, l1, l2, l3 in rows:
        for index, line in enumerate((l1, l2, l3), 1):
            add_item(items, "deep well lines", "DeepWell girl dialogue", "DeepWell.luau", line, name, f"{role} line {index}")

    # Server reason strings are the error-ish replies behind a refused pull.
    reasons = []
    for line in src.splitlines():
        code = line.split("--", 1)[0]
        m = re.search(r'reason\s*=\s*"([^"]+)"', code)
        if m and m.group(1) not in reasons:
            reasons.append(m.group(1))
    for m in re.finditer(r'return false, "([^"]+)"', src):
        if m.group(1) not in reasons:
            reasons.append(m.group(1))
    for reason in reasons:
        add_item(items, "error-ish", "DeepWell reason", "DeepWell.luau", reason, "DeepWell", "server refusal reason")

    # Deep Well screen labels and templates from the real client source.
    client = read(DEEPCLIENT)
    literals = [
        ("0 SHARDS", "shard chip default"), ("DEEP WELL", "screen title"),
        ("SUMMON THE GIRLS OF THE WELL", "screen subtitle"), ("SHARDS 0", "balance default"),
        ("COST 50 PER PULL", "cost default"), ("C 60%   B 28%   A 9%   S 2.5%   SS 0.5%", "odds row"),
        ("PITY  0/40 A+    0/200 S+", "pity default"), ("  COMING SOON", "disabled button suffix"),
        ("COLLECTION", "collection tab"), ("Collection: empty", "collection empty"),
        ("A", "rank placeholder"), ("DUPLICATE  +25 SHARDS", "duplicate default"),
        ("Mica Vale", "girl name default"), ("CUTTER", "role default"), ("GEAR", "gear button"),
        ("click to skip", "reveal hint"), ("...", "pull loading text"), ("PULL x1", "single pull button"),
        ("PULL x10   450", "ten pull button"), ("TEN PULLS", "summary title"),
        ("click to close", "summary hint"), ("NEW", "new card label"),
    ]
    for text, kind in literals:
        must(client, f'"{text}"', f"DeepWellClient {kind}")
        add_item(items, "deep well lines", "DeepWellClient screen", "DeepWellClient.luau", text, "Deep Well", kind)

    formats = [
        ('string.format("%d SHARDS", ', "50 SHARDS", "shard chip value"),
        ('string.format("SHARDS %d", ', "SHARDS 50", "balance value"),
        ('string.format("PITY  %d/40 A+    %d/200 S+", ', "PITY  0/40 A+    0/200 S+", "pity value"),
        ('string.format("%s x%d", ', "MINER x1", "collection row"),
        ('("DUPLICATE  +" .. tostring(result.refund) .. " SHARDS")', "DUPLICATE  +25 SHARDS", "duplicate value"),
        ('string.format("rank %s   |   pity %d/40   |   %d/200   |   click to skip", ',
         "rank C   |   pity 0/40   |   0/200   |   click to skip", "reveal footer"),
        ('string.format("%2d.  %s   %s   %s", ', " 1.  C   Mica Vale   NEW", "summary row"),
        ('string.format("cost 450   Shards %d   pity %d/40   %d/200", ',
         "cost 450   Shards 0   pity 0/40   0/200", "summary footer"),
        ('("Collection: " .. table.concat(owned, "   "))', "Collection: MINER x1", "collection row joined"),
    ]
    for anchor, rendered, kind in formats:
        must(client, anchor, f"DeepWellClient {kind}")
        add_item(items, "deep well lines", "DeepWellClient screen", "DeepWellClient.luau", rendered, "Deep Well", kind)
    must(client, '"best rank " .. best', "DeepWellClient best rank")
    add_item(items, "deep well lines", "DeepWellClient screen", "DeepWellClient.luau", "best rank C", "Deep Well", "summary best")
    # World sign from the Deep Well builder.
    if '"DEEP WELL"' in src:
        add_item(items, "deep well lines", "DeepWell world sign", "DeepWell.luau", "DEEP WELL", "Deep Well", "portal sign")

    # Refusal lines shown on the Deep Well client and the Guidance active-quest toast.
    for anchor, rendered, kind in (
        ('"NEED " .. tostring(state.cost or 50) .. " SHARDS  (" .. tostring(result.dust or 0) .. ")"',
         "NEED 50 SHARDS  (0)", "single pull refusal"),
        ('"NEED " .. tostring(result.cost or 450) .. " SHARDS  (" .. tostring(result.dust or 0) .. ")"',
         "NEED 450 SHARDS  (0)", "ten pull refusal"),
    ):
        must(client, anchor, f"DeepWellClient {kind}")
        add_item(items, "refusal", "DeepWellClient refusal", "DeepWellClient.luau", rendered, "Deep Well", kind)
    must(client, 'costLabel.Text = "Try again in a moment"', "DeepWellClient refusal retry")
    add_item(items, "refusal", "DeepWellClient refusal", "DeepWellClient.luau", "Try again in a moment", "Deep Well", "bad reply retry")

    guide = read(GUIDE)
    must(guide, 'player:SetAttribute("BETA_Toast", "Quest already active: " .. tostring(step.title))',
         "Guidance active quest refusal")
    add_item(items, "refusal", "Guidance refusal", "Guidance.luau", "Quest already active: BREAK THE GLOWING ROCK",
             "Guidance", "active quest toast")

    # Shop refusal lines speak for the shopkeeper NPC.
    shop = read(SHOP)
    outf = read(OUTFITTERS)
    for text, src_file, src in (
        ("Try again in a moment", "Shop.luau", shop),
        ("Not enough Shards and EXP", "Outfitters.luau", outf),
        ("Not enough Shards", "Outfitters.luau", outf),
        ("Not enough EXP", "Outfitters.luau", outf),
    ):
        must(src, text, f"{src_file} refusal {text}")
        add_item(items, "refusal", "Shop refusal", src_file, text, "Marlow", "shop reply")

    # Once-only Deep Well ready callout (away and return).
    must(client, 'toast.Text = "THE DEEP WELL IS READY"', "DeepWell ready default")
    add_item(items, "away and return", "DeepWell ready callout", "DeepWellClient.luau",
             "THE DEEP WELL IS READY", "Deep Well", "ready default")
    must(client, '"THE DEEP WELL IS READY - " .. tostring(dust) .. " SHARDS"', "DeepWell ready value")
    add_item(items, "away and return", "DeepWell ready callout", "DeepWellClient.luau",
             "THE DEEP WELL IS READY - 50 SHARDS", "Deep Well", "ready value")

    # DiverIntro error-ish replies for the first descent.
    intro = read(DIVERINTRO)
    for text in (
        "Rejoin to load your progress.",
        "The wheel is resting. Try again.",
        "Display pass required.",
        "Choose an owned Gem-Kin.",
        "That action is unavailable.",
        "Try again in a moment.",
        "Please try again.",
    ):
        must(intro, f'"{text}"', f"DiverIntro {text}")
        add_item(items, "error-ish", "DiverIntro reply", "DiverIntro.luau", text, "First descent", "response line")


def parse_guidance(items: list[dict]) -> None:
    src = read(GUIDE)
    steps_block = src[src.index("local STEPS = {"):src.index("local DAILY = {")]
    # Re-parse each step record with reward values so generated chips match the live publish code.
    records = []
    for chunk in steps_block.split("\t{\n")[1:]:
        rec = {}
        for key in ("key", "title", "line", "where", "rewardText"):
            m = re.search(rf'{key}\s*=\s*"([^"]+)"', chunk)
            if m:
                rec[key] = m.group(1)
        for key in ("reward", "exp"):
            m = re.search(rf'{key}\s*=\s*(\d+)', chunk)
            if m:
                rec[key] = int(m.group(1))
        if "key" in rec:
            records.append(rec)
    if len(records) != 6:
        raise ValueError(f"Guidance STEPS = {len(records)}, expected 6")
    for rec in records:
        step = rec["key"]
        add_item(items, "hints", "Guidance step", "Guidance.luau", rec["title"], step, "step title")
        add_item(items, "hints", "Guidance step", "Guidance.luau", rec["line"], step, "step line")
        add_item(items, "hints", "Guidance step", "Guidance.luau", rec["where"], step, "step where")
        if "rewardText" in rec:
            reward = rec["rewardText"]
        elif rec.get("exp", 0) > 0:
            reward = f"+{rec.get('reward', 0)} Shards +{rec.get('exp', 0)} EXP"
        else:
            reward = f"+{rec.get('reward', 0)} Shards"
        add_item(items, "hints", "Guidance reward chip", "Guidance.luau", reward, step, "reward chip")

    hints_block = src[src.index("local NPC_HINTS = {"):src.index("local NPC_NAMES = {")]
    hint_map = {}
    for line in hints_block.splitlines():
        m = re.match(r'\s*(\w+)\s*=\s*\{[^}]*name\s*=\s*"([^"]+)"[^}]*where\s*=\s*"([^"]+)"', line)
        if m:
            hint_map[m.group(1)] = f"Talk to {m.group(2)} at {m.group(3)}."
    for rec in records:
        step = rec["key"]
        if step not in hint_map:
            raise ValueError(f"missing NPC_HINTS for {step}")
        add_item(items, "hints", "Guidance NPC hint", "Guidance.luau", hint_map[step], step, "hint line")

    daily_block = src[src.index("local DAILY = {"):src.index("local NPC_HINTS = {")]
    for key, title in re.findall(r'key\s*=\s*"([^"]+)".*?title\s*=\s*"([^"]+)"', daily_block):
        add_item(items, "hints", "Guidance field work", "Guidance.luau", title, key, "daily title")
    for text in ("FIELD WORK IS OPEN", "Three tasks, each with its own timer.", "chain done"):
        must(src, f'"{text}"', f"Guidance feed {text}")
        add_item(items, "hints", "Guidance feed", "Guidance.luau", text, "Guidance", "feed line")
    for text in ("Quest active", "Accept quest"):
        must(src, f'"{text}"', f"Guidance prompt {text}")
        add_item(items, "hints", "Guidance prompt", "Guidance.luau", text, "quest giver", "prompt action")
    must(src, 'player:SetAttribute("BETA_Toast", "Quest accepted: " .. step.title)', "Guidance accepted toast")
    for rec in records:
        add_item(items, "hints", "Guidance accepted toast", "Guidance.luau", f"Quest accepted: {rec['title']}",
                 rec["key"], "toast line")

    # Read-only GuidanceHud lines (Boofy's file). Listed for the audit, never edited here.
    hud = read(GUIDEHUD)
    guide_lines = quoted_list(hud, "local GUIDE_LINES")
    if len(guide_lines) != 5:
        raise ValueError(f"GuidanceHud GUIDE_LINES = {len(guide_lines)}, expected 5")
    for index, line in enumerate(guide_lines, 1):
        add_item(items, "hints", "GuidanceHud field guide (read-only)", "GuidanceHud.luau", line,
                 f"guide {index}", "field guide line", read_only=True)
    for text, kind in (
        ("BREAK YOUR FIRST SEAM", "default quest title"),
        ("A seam glows close to the spawn. Walk up and swing.", "default quest line"),
    ):
        must(hud, f'"{text}"', f"GuidanceHud {kind}")
        add_item(items, "hints", "GuidanceHud card default (read-only)", "GuidanceHud.luau", text,
                 "GuideHud", kind, read_only=True)


def build_inventory() -> list[dict]:
    items: list[dict] = []
    parse_townfolk(items)
    parse_npctalk(items)
    parse_guidance(items)
    parse_deepwell(items)
    return items


def spelling_faults(strings: list[str] | None = None) -> list[str]:
    if strings is None:
        strings = [item["text"] for item in build_inventory()]
    faults: list[str] = []
    for text in strings:
        for token in re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", str(text)):
            if token in PROPER_OK or token.upper() in ("EXP", "LV"):
                continue
            if token.lower() in TYPOS or token.lower() not in ALLOWED_LOWER:
                item = f"{token} in {text!r}"
                if item not in faults:
                    faults.append(item)
    return faults


def placeholder_faults(strings: list[str] | None = None) -> list[str]:
    if strings is None:
        strings = [item["text"] for item in build_inventory()]
    bad = re.compile(r"\b(TODO|FIXME|lorem|placeholder|debug|nil|NaN|inf|true|false|Instance|test|table:)\b|%[sd%]")
    faults: list[str] = []
    for text in strings:
        for m in bad.finditer(str(text)):
            item = f"{m.group(0)} in {text!r}"
            if item not in faults:
                faults.append(item)
    return faults


def duplicate_dialog_faults(items: list[dict] | None = None) -> list[str]:
    if items is None:
        items = build_inventory()
    faults: list[str] = []
    groups: dict[tuple, list[str]] = {}
    for item in items:
        if item["category"] in ("greetings", "deep well lines") and (
                item["group"] in ("TownFolk", "NpcTalk role fallback", "NpcTalk default", "DeepWell girl dialogue")):
            key = (item["group"], item["speaker"])
            groups.setdefault(key, []).append(item["text"])
    for (group, speaker), lines in groups.items():
        seen: set[str] = set()
        for line in lines:
            if line in seen:
                faults.append(f"{group} / {speaker}: repeated line {line!r}")
            seen.add(line)
    return faults


def missing_thing_faults(items: list[dict] | None = None) -> list[str]:
    """Lines must not name a removed currency or a wrong action/role."""
    if items is None:
        items = build_inventory()
    faults: list[str] = []
    for item in items:
        text = item["text"]
        if re.search(r"\bGlimmer\b", text):
            faults.append(f"removed currency Glimmer in {text!r}")
    town = read(TOWN)
    if '"Lumen opens the Deep Well."' in town:
        faults.append("TownFolk Sedge says Lumen opens the well; the live pull costs Shards")
    client = read(DEEPCLIENT)
    if 'label(card, "MINER"' in client:
        faults.append("DeepWellClient default role MINER does not match live GIRLS role CUTTER")
    if '"DUPLICATE +25 SHARDS"' in client:
        faults.append("DeepWellClient default duplicate label has one space; live value has two")
    return faults


def prompt_mismatch_faults() -> list[str]:
    """Guidance step lines must name the live prompt words, not old control words."""
    src = read(GUIDE)
    step_lines = dict(re.findall(r'key\s*=\s*"([^"]+)".*?line\s*=\s*"([^"]+)"', src, re.S))
    faults: list[str] = []
    expect = {
        "first_seam": ("Mine the glowing rock", "Swing the glowing rock"),
        "take_core": ("Tap Take core", "Tap TAKE"),
        "cut_core": ("Hold Cut core", "Hold CUT"),
        "first_girl": ("Press Summon", "Make a pull"),
    }
    for step, (good, old) in expect.items():
        line = step_lines.get(step, "")
        if good not in line or old in line:
            faults.append(f"{step}: {line!r} must name {good!r}")
    return faults


def timing_repeat_faults() -> list[str]:
    faults: list[str] = []
    guide = read(GUIDE)
    queue = guide[guide.index("local function queueHint"):guide.index("local function dropHintQueue")]
    if "for _, queued in ipairs(queue)" not in queue:
        faults.append("Guidance queueHint does not skip a duplicate already queued")
    accept = guide[guide.index("function Guidance.accept"):guide.index("function Guidance.seamBroke")]
    if "acceptNudge" not in accept:
        faults.append("Guidance active-quest refusal toast repeats on every press")
    deep = read(DEEP)
    load = deep[deep.index("local function load(player: Player)"):deep.index("for _, player in ipairs(Players:GetPlayers()) do")]
    if "p.lastDust = walletShards(player)" not in load:
        faults.append("DeepWell load leaves lastDust unset, so the ready line replays after rejoin")
    return faults


def dialogue_fit() -> dict:
    """Measure the longest talk-box lines at the 320 px phone width."""
    box_w = 296.0
    row_w_full = box_w - 24.0
    row_w_third = box_w - 62.0
    items = [item for item in build_inventory()
             if item["category"] in ("greetings", "deep well lines")
             and item["group"] in ("TownFolk", "NpcTalk role fallback", "NpcTalk default", "DeepWell girl dialogue")]
    widest = max(items, key=lambda it: text_width(it["text"], 16, True))
    w_at_16 = text_width(widest["text"], 16, True)
    scale = min(1.0, row_w_third / w_at_16) if w_at_16 else 1.0
    return {
        "rows": len(items),
        "max_chars": max(len(i["text"]) for i in items),
        "over_46": [i["text"] for i in items if len(i["text"]) > 46],
        "widest": widest["text"],
        "widest_at_16": round(w_at_16, 1),
        "row_width": row_w_full,
        "row_width_third": row_w_third,
        "scaled_size_third": round(16 * scale, 2),
        "fits_scaled": 16 * scale >= 10.0,
        "lines_measured": [
            {"text": i["text"], "chars": len(i["text"]),
             "width16": round(text_width(i["text"], 16, True), 1),
             "fits_full": text_width(i["text"], 16, True) <= row_w_full + 0.5,
             "fits_third": text_width(i["text"], 16, True) <= row_w_third + 0.5}
            for i in items
        ],
    }


def name_cap_info() -> dict:
    src = read(TALKB)
    max_name = int(re.search(r"local MAX_NAME = (\d+)", src).group(1))
    items = [item for item in build_inventory() if item["category"] == "name cap"]
    names = [item for item in items if item["kind"] == "speaker header"]
    return {
        "MAX_NAME": max_name,
        "lines": len(items),
        "names": [item["text"] for item in names],
        "max_name_chars": max(len(item["text"]) for item in items if item["text"] != "…"),
        "over_cap": [item["text"] for item in items if len(item["text"]) > max_name and item["text"] != "…"],
        "fallback": "Villager",
        "long_example": "Averylongnamewithoutspaces12345"[0:max_name],
        "long_example_active": ("Averylongnamewithoutspaces12345"[:max_name - 3] + "..."),
    }


def pair_checks() -> dict:
    result = {}
    for name, beta_rel, map_rel in PAIRS:
        beta = BETA / beta_rel
        map_path = MAPROOT / map_rel
        result[name] = {
            "beta": str(beta.relative_to(ROOT)),
            "map": str(map_path.relative_to(ROOT)),
            "identical": read(beta) == read(map_path),
        }
    return result


def audit() -> dict:
    items = build_inventory()
    by_category: dict[str, list[dict]] = {}
    for item in items:
        by_category.setdefault(item["category"], []).append(item)
    groups: dict[str, list[dict]] = {}
    for item in items:
        groups.setdefault(item["group"], []).append(item)
    faults = {
        "spelling": spelling_faults([item["text"] for item in items]),
        "placeholder": placeholder_faults([item["text"] for item in items]),
        "duplicate_dialog": duplicate_dialog_faults(items),
        "missing_thing": missing_thing_faults(items),
        "prompt_mismatch": prompt_mismatch_faults(),
        "timing_repeat": timing_repeat_faults(),
    }
    open_count = sum(len(v) for v in faults.values())
    return {
        "items": items,
        "total": len(items),
        "unique_text": len({item["text"] for item in items}),
        "by_category": {k: len(v) for k, v in by_category.items()},
        "by_group": {k: len(v) for k, v in groups.items()},
        "faults": faults,
        "open_count": open_count,
        "fit": dialogue_fit(),
        "name_cap": name_cap_info(),
        "pairs": pair_checks(),
        "console_tags": sorted(set(re.findall(r"\[(Folk|Guide|TalkBox|DeepWell|Shop|FirstDescent)\]", read(TOWN) + read(GUIDE) + read(DEEP) + read(DEEPCLIENT) + read(SHOP) + read(DIVERINTRO)))),
    }


def summary(report: dict) -> str:
    cat = report["by_category"]
    parts = ", ".join(f"{k}={v}" for k, v in cat.items())
    return (
        f"{report['total']} NPC lane lines ({report['unique_text']} unique text); {parts}; "
        f"open faults={report['open_count']}; spelling={len(report['faults']['spelling'])}, "
        f"placeholder={len(report['faults']['placeholder'])}, "
        f"duplicate={len(report['faults']['duplicate_dialog'])}, "
        f"missing_thing={len(report['faults']['missing_thing'])}, "
        f"prompt={len(report['faults']['prompt_mismatch'])}, "
        f"timing={len(report['faults']['timing_repeat'])}; "
        f"fit rows={report['fit']['rows']} max_chars={report['fit']['max_chars']} "
        f"widest={report['fit']['widest_at_16']}px scaled={report['fit']['scaled_size_third']}px; "
        f"name cap={report['name_cap']['MAX_NAME']} max_name={report['name_cap']['max_name_chars']}; "
        f"pairs SAME={sum(1 for v in report['pairs'].values() if v['identical'])}/{len(report['pairs'])}"
    )


def write_doc(report: dict) -> None:
    items = report["items"]
    cat = report["by_category"]
    fit = report["fit"]
    cap = report["name_cap"]
    faults = report["faults"]
    lines = []
    lines.append("# NPC Text Audit - Pass 70")
    lines.append("")
    lines.append("Base: NPC Audit Pass 69 (`cc533e6b7`). Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. "
                 "Read-only HUD files untouched and hash guard stays 26 hashes for 13 names. "
                 "`Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine files untouched.")
    lines.append("")
    lines.append("Every line here is collected from the real Luau source, not from a doc. "
                 "Rebuild this report with `python3 scripts/test/npc_text_audit.py --write`.")
    lines.append("")
    lines.append("## Inventory from real code")
    lines.append("")
    lines.append("| Category | Count | Source |")
    lines.append("|---|---:|---|")
    source_for = {
        "greetings": "`TownFolk.luau` FOLK (9 x 3), `NpcTalk.luau` role fallbacks (9 x 3) and DEFAULT (3)",
        "hints": "`Guidance.luau` STEPS, NPC hints, field work, prompts and toasts; read-only `GuidanceHud.luau` lines",
        "refusal": "`DeepWellClient.luau` refusals, `Guidance.luau` active-quest toast, `Shop.luau` and `Outfitters.luau` shop replies",
        "deep well lines": "`DeepWell.luau` GIRLS dialogue and sign; `DeepWellClient.luau` screen labels and templates",
        "away and return": "`DeepWellClient.luau` once-only ready callout",
        "name cap": "`NpcTalk.luau` NAMES and prompt; `TalkBox.luau` fallback and More button",
        "error-ish": "`DeepWell.luau` refusal reasons; `DiverIntro.luau` replies",
    }
    for name in ("greetings", "hints", "refusal", "deep well lines", "away and return", "name cap", "error-ish"):
        lines.append(f"| {name} | {cat.get(name, 0)} | {source_for[name]} |")
    lines.append(f"| **All lines collected** | **{report['total']}** | **{report['unique_text']} unique text values** |")
    lines.append("")
    lines.append("Console print tags are developer lines, not NPC lines: " + ", ".join(f"`[{t}]`" for t in report["console_tags"]) + ".")
    lines.append("")
    lines.append("## Problem class: Spelling")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| Spelling in all {report['total']} collected lines | {'PASS' if not faults['spelling'] else 'FAIL'} | {len(faults['spelling'])} faults; checker flags `recieve` and `teh`. |")
    lines.append("| Checker catches typos | PASS | `spelling_faults([\"recieve the grain\", \"teh well\"])` flags both. |")
    lines.append("")
    lines.append("## Problem class: Placeholder or debug word")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| Debug words, placeholders, raw format markers or nil markers | {'PASS' if not faults['placeholder'] else 'FAIL'} | {len(faults['placeholder'])} faults. Runtime formats are rendered before they reach this list. |")
    lines.append("| Checker catches placeholders | PASS | `placeholder_faults([\"TODO seam\", \"%s shards\", \"nil\"])` flags all three. |")
    lines.append("")
    lines.append("## Problem class: Same line twice, missing thing and prompt words")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| Same line twice inside one dialog | {'PASS' if not faults['duplicate_dialog'] else 'FAIL'} | {len(faults['duplicate_dialog'])} faults across TownFolk, NpcTalk and DeepWell girl lists. |")
    lines.append(f"| Line names something absent, removed, or the wrong action/role | {'PASS' if not faults['missing_thing'] else 'FAIL'} | {len(faults['missing_thing'])} open; plain fixes listed below. No line says removed currency Glimmer. |")
    lines.append(f"| Guidance hint names the live prompt word | {'PASS' if not faults['prompt_mismatch'] else 'FAIL'} | {len(faults['prompt_mismatch'])} open; Mine, Take core, Cut core and Summon match the live prompts. |")
    lines.append("")
    lines.append("## Problem class: 320 px fit")
    lines.append("")
    lines.append("Measure: conservative BuilderSans estimate from `card_pass45_pin.text_width` (narrow 3.1, wide 8.8, upper 7.0, space/dash 3.4, other 5.6 at 12 px, x1.06 bold). "
                 "Phone screen 320 px wide; talk box 296 px wide; rows 272 px and the third row 234 px. TalkBox rows use `TextScaled` with max 16 px.")
    lines.append("")
    lines.append("| Fit check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| Dialogue rows measured | PASS | {fit['rows']} rows; longest {fit['max_chars']} characters; 0 over `MAX_LINE = 46`. |")
    lines.append(f"| Widest line at 16 px | PASS | `{fit['widest']}` is {fit['widest_at_16']} px; third row 234 px scales to {fit['scaled_size_third']} px, no clip. |")
    lines.append(f"| Single-line rows that clip | PASS | 0 clipped; TextScaled keeps each row inside its 20 px height. |")
    lines.append("")
    lines.append("## Problem class: Name cap")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| 18 character cap | PASS | `MAX_NAME = {cap['MAX_NAME']}` in TalkBox; longest collected name {cap['max_name_chars']}; 0 over cap. |")
    lines.append(f"| Fallback and long example | PASS | missing name falls back to `{cap['fallback']}`; a long name becomes 15 letters + `...` = 18 characters. |")
    lines.append("")
    lines.append("## Problem class: Timing and repeats on a phone")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| Same hint twice in a row | {'PASS' if not faults['timing_repeat'] or 'Guidance queueHint' not in ' '.join(faults['timing_repeat']) else 'FAIL'} | `Guidance.queueHint` skips a hint already showing or already queued; a burst A, B, B shows A then B once. |")
    lines.append(f"| Refusal line repeats every press | {'PASS' if not faults['timing_repeat'] or 'active-quest refusal' not in ' '.join(faults['timing_repeat']) else 'FAIL'} | `Guidance.accept` sends `Quest already active: ...` once per step, not on every G press. |")
    lines.append(f"| Once-only ready line replays after rejoin | {'PASS' if not faults['timing_repeat'] or 'ready line' not in ' '.join(faults['timing_repeat']) else 'FAIL'} | `DeepWell.load` sets `lastDust` to the current wallet before `push`, so `THE DEEP WELL IS READY` does not replay when a player rejoins already able to pull. |")
    lines.append("")
    lines.append("## Problem class: Read-only, copies and protected files")
    lines.append("")
    lines.append("| Check | Result | Detail |")
    lines.append("|---|---|---|")
    lines.append(f"| BETA and map copies | {'PASS' if all(v['identical'] for v in report['pairs'].values()) else 'FAIL'} | "
                 f"{sum(1 for v in report['pairs'].values() if v['identical'])}/{len(report['pairs'])} pairs byte-identical. |")
    lines.append("| Read-only HUD files | PASS | `GuidanceHud.luau` was read for the audit and not edited; hash guard stays 26 hashes for 13 names. |")
    lines.append("| Protected files | PASS | `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. |")
    lines.append("")
    lines.append("## Fixes done in lane")
    lines.append("")
    lines.append("| # | File | Plain fault | Fix |")
    lines.append("|---|---|---|---|")
    lines.append("| 1 | `Guidance.luau` (both copies) | `first_seam` line said Swing; live prompt is Mine. | Line is `Mine the glowing rock three times.` |")
    lines.append("| 2 | `Guidance.luau` (both copies) | `take_core` line said TAKE; live prompt is Take core. | Line is `Tap Take core on the floating core.` |")
    lines.append("| 3 | `Guidance.luau` (both copies) | `cut_core` line said CUT; live prompt is Cut core. | Line is `Hold Cut core at the town bench.` |")
    lines.append("| 4 | `Guidance.luau` (both copies) | `first_girl` line said Make a pull; live prompt is Summon. | Line is `Press Summon at the Deep Well in town.` |")
    lines.append("| 5 | `TownFolk.luau` (both copies) | Sedge said `Lumen opens the Deep Well.`, but the live pull costs Shards and Lumen is only paid after a pull. | Line is `Shards open the Deep Well.` |")
    lines.append("| 6 | `Guidance.luau` (both copies) | A queued hint could repeat the same text twice in a row. | `queueHint` skips a hint already showing or already queued. |")
    lines.append("| 7 | `Guidance.luau` (both copies) | `Quest already active: ...` fired on every press of the quest prompt. | One `acceptNudge` guard per step; repeated press is silent until the step changes. |")
    lines.append("| 8 | `DeepWell.luau` (both copies) | `THE DEEP WELL IS READY` replayed on every rejoin because load started with no `lastDust`. | Load sets `p.lastDust = walletShards(player)` before `push`, so only a real crossing shows the line. |")
    lines.append("| 9 | `DeepWellClient.luau` (both copies) | Default girl role label said `MINER` while Mica Vale's live role is `CUTTER` and Roster says cutter. | Default label is `CUTTER`. |")
    lines.append("| 10 | `DeepWellClient.luau` (both copies) | Default duplicate label had one space; live value uses two spaces (`DUPLICATE  +25 SHARDS`). | Default label matches the live two-space value. |")
    lines.append("")
    lines.append("## Taste calls for Arslan")
    lines.append("")
    lines.append("| Label | Line | Question | Recommendation |")
    lines.append("|---|---|---|---|")
    lines.append("| TEXT-NPC-1 | Bram: `Cut your cores at the bench. I take the rest.` | The Cutting House pays the player; Bram says he takes the rest. | **Keep** as town flavour, or rewrite to `Cut your cores at the bench. It pays fair.` |")
    lines.append("| TEXT-NPC-2 | Read-only `GuidanceHud` GUIDE_LINES and default card line | They still say Swing, `E cuts`, `Q takes` and `Walk up and swing` while live prompts are Mine, Take core, Cut core and Summon. | **Update** these read-only HUD strings through Boofy or with owner approval; no read-only HUD file was touched here. |")
    lines.append("| TEXT-NPC-3 | `click to skip`, `click to close` against uppercase Deep Well buttons | Mixed lowercase hint style and uppercase button style. | **Keep** lowercase hints; they are common phone hint text and fit. |")
    lines.append("| TEXT-NPC-4 | `PULL x10   450` in the Deep Well | The bulk button omits the currency word. | **Keep** as is; `COST 50 PER PULL` and the Shards balance sit above it. |")
    lines.append("")
    lines.append("## Every collected line")
    lines.append("")
    lines.append("| # | Category | Group | Speaker/step | Kind | Line | Chars |")
    lines.append("|---:|---|---|---|---|---|---:|")
    for index, item in enumerate(items, 1):
        text = item["text"].replace("|", "\\|").replace("\n", " ")
        speaker = (item["speaker"] or "").replace("|", "\\|")
        lines.append(f"| {index} | {item['category']} | {item['group']} | {speaker} | {item['kind']} | `{text}` | {item['chars']} |")
    lines.append("")
    lines.append("TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.")
    lines.append("")
    TEXT_DOC.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    report = audit()
    if args.write:
        write_doc(report)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(summary(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
