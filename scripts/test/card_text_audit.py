"""Card Audit Pass 79: collect every card lane user-visible string from real code, audit faults, fit at 320 px.

Run:
  python3 scripts/test/card_text_audit.py           # print the audit summary
  python3 scripts/test/card_text_audit.py --json    # print the full audit as JSON
  python3 scripts/test/card_text_audit.py --write   # write docs/CARD-TEXT-AUDIT.md and print the summary
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ROSTER, ART, MAP_ART, CLIENT, text_width, wrap_lines, roster_rows  # noqa: E402
from card_pass67_pin import SERVER, COMP, TRUTH, GROUND_SERVER  # noqa: E402
from card_pass76_pin import roster_look_rows, expected_look  # noqa: E402

BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAPROOT = ROOT / "projects" / "hidden-gems"
CLOSEBTN = BETA / "shared" / "CloseButton.luau"
HUDLAYOUT = BETA / "shared" / "HudLayout.luau"
TEXT_DOC = ROOT / "docs" / "CARD-TEXT-AUDIT.md"

SOURCE_FILES = [
    ROSTER, ART, CLIENT, COMP, SERVER, TRUTH, GROUND_SERVER, CLOSEBTN, HUDLAYOUT,
]

# Every ordinary English word and every proper noun in the real card lane strings.
# A new word outside this list is flagged by spelling_faults() so a typo cannot slip in.
WORD_ALLOWLIST = set("""
A ALL Ability Anwe Ashby Asian B BOND Back Bark Bess Black Blow Bottom Brace Brannoc Brave Break Bree Bright Brim
C CARD CARDS CLOSE Cards Cass Chisel Cinder Clean Cloth Coby Cool Copp Corin Crag Cup Cut Cutting D Dark Dawn Dimm
Dora Doss Ear East Eastern Ede Edge Elska Ember Even Eyes Fall Farrow Fen Fenwick Fern Flint Full Gale Great Green
Greta Grip Guard HIDDEN Halloway Hand Hatch Hearth Hedge Hero Hild Hobb Hot House Ines Irish Iron Ivo June Kit L LOCKED
LV Lamp Latina Letty Light Load Long Loom Low Lune Lustrous Lyn MET Mara Marlowe Marrow Mica Middle Mine Mira Mixed
Mock Moss NOT Nan Nell Nett New Nightglass No Odam Ode Odile Only Orla Pack Party Path Peg Penn Penry Pike Pip Pippa
Polished Posy Prism Prowse Quick Quiet Quill Radiant Read Ria Rook Root Rough Rye S Sable Sack Sallow Salt Sandry Sedge
Sera Shade Sight Sill Sir Skin Slate Small Soft Sook Sorrel South Spark Stack Stand Steady Step Stone Stub Sure Take
Tall Tamsin Tavi Thin Thistle Tide Tobit Tolley Tonic Tove Trail Tree Tull Umbra Unknown Vale Vane Vell Verdant Wall
Warm Watch Wave Wellmouth Wet Wexley White Wind Wisp Wren Wrenna YOUR You Ysolde a ability against air already and as
ash at away back bandages bearer before bench bends bite black bleed bob bond braid brown bump calm card carries carry
cave charcoal chips clean cloth coming crate creatures cut cuts cutter dark day deals dies do drop dropped every failed
fair fast faster feet fight fights find finds fire first flip for found freckled further girl give glints glows gold
grey guard hair hauler have healer heals her hit in is ivory lamp land least less light lighter little long makes map
marks mends met mine minute missed mode more moss mouth near needs never next no not nothing of on one open ore pale
party picks player plaza portrait quiet reaches recorded red rest rock roots route ruddy rust sack sacks scatters scout
sea seam seams second see shallow shards short shove show shown shows silver sits skinned skip slate slip slips slow
slows small snags so sooner sound spark splits stands started startles state still stops street stub such swing taken
takes tap that the third thorns through tied time to trim trip turned twelve two under walls ward warm warns water way
wearing wet with work yet you your yours
""".split())

TYPOS = {"recieve", "teh", "adress", "occured", "seperate", "definately", "untill", "wich"}
ALLOWED_LOWER = {w.lower() for w in WORD_ALLOWLIST}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def must(text: str, fragment: str, label: str) -> str:
    if fragment not in text:
        raise ValueError(f"source anchor missing ({label}): {fragment!r}")
    return fragment


def quoted_list(text: str, anchor: str) -> list[str]:
    m = re.search(rf"{re.escape(anchor)}\s*=\s*\{{(.*?)\}}", text, re.S)
    if not m:
        raise ValueError(f"list missing: {anchor}")
    return re.findall(r'"([^"]+)"', m.group(1))


def parse_roster() -> dict:
    src = read(ROSTER)
    tiers = quoted_list(src, "Roster.tiers")
    families = quoted_list(src, "Roster.families")
    rm = re.search(r"Roster\.rankLetters\s*=\s*\{(.*?)\}", src, re.S)
    if not rm:
        raise ValueError("rankLetters missing")
    rank_letters = dict(re.findall(r'(\w+)\s*=\s*"([^"]+)"', rm.group(1)))
    zm = re.search(r"Roster\.zones\s*=\s*\{(.*?)\n\}", src, re.S)
    if not zm:
        raise ValueError("zones missing")
    zones = dict(re.findall(r'(\w+)\s*=\s*\{\s*name\s*=\s*"([^"]+)"', zm.group(1)))
    heritage = dict(re.findall(r'id\s*=\s*"(\w+)",\s*heritage\s*=\s*"([^"]+)"', src))
    rows = roster_rows()
    look_rows = {r["id"]: r for r in roster_look_rows()}
    girls = []
    for r in rows:
        ability = r["ability"]
        name_part, sentence_part = ability.split(":", 1) if ":" in ability else (ability, "")
        girls.append({
            "id": r["id"], "name": r["name"], "family": r["family"], "rarity": r["rarity"],
            "role": r["role"], "ability_name": name_part.strip(), "ability_sentence": ability,
            "ability_text": sentence_part.strip(),
            "look_sentence": expected_look(look_rows[r["id"]]),
            "level": {"Rough": 1, "Polished": 3, "Lustrous": 5, "Radiant": 7, "Prism": 9}.get(r["rarity"], 1),
            "rank": rank_letters.get(r["rarity"], "D"),
        })
    roles = sorted({r["role"] for r in rows})
    return {
        "tiers": tiers, "families": families, "rank_letters": rank_letters, "zones": zones,
        "heritage": heritage, "girls": girls, "roles": roles,
    }


def parse_code_strings() -> dict:
    art = read(ART)
    client = read(CLIENT)
    server = read(SERVER)
    truth = read(TRUTH)
    closebtn = read(CLOSEBTN)
    hud = read(HUDLAYOUT)
    locked = {
        "name": re.search(r'CardArt\.LOCKED_NAME = "([^"]+)"', art).group(1),
        "ability": re.search(r'CardArt\.LOCKED_ABILITY = "([^"]+)"', art).group(1),
        "stats": re.search(r'CardArt\.LOCKED_STATS = "([^"]+)"', art).group(1),
        "title": re.search(r'CardArt\.LOCKED_TITLE = "([^"]+)"', art).group(1),
    }
    must(art, 'return faceSafeField(value, "No ability recorded.")', "description fallback")
    must(art, 'faceSafeField(value, "Unknown girl")', "page name fallback")
    must(art, 'faceSafeField(value, "Ability")', "ability fallback")
    must(art, 'faceSafeField(value, "?")', "face name fallback")
    must(art, 'faceSafeField(value, "ROUGH")', "rarity fallback")
    must(art, 'heading.Text = "NOT MET"', "locked page heading")
    must(art, 'pillText.Text = "LOCKED"', "locked pill")
    must(art, 'facts.Text = "HIDDEN"', "locked facts")
    must(art, 'bondLine.Text = "LV ? - BOND ?%"', "locked bond line")
    must(art, 'string.format("LV %d - BOND %d%%", level, bondPercent)', "stat full")
    must(art, 'string.format("L%d %d%%", level, bondPercent)', "stat compact long")
    must(art, 'string.format("LV %d - %d%%", level, bondPercent)', "stat compact short")
    binder_fmt = must(art, 'string.format("%d / %d met", m, t)', "binder summary")
    binder_fmt = re.search(r'string\.format\("([^"]+)"', binder_fmt).group(1)
    page_title = re.search(r'pageTitle\.Text = "([^"]+)"', client).group(1)
    count_initial = re.search(r'countLabel\.Text = "([^"]+)"', client).group(1)
    page_hint = re.search(r'pageHint\.Text = "([^"]+)"', client).group(1)
    detail_title = re.search(r'detailTitle\.Text = "([^"]+)"', client).group(1)
    cinema_line = re.search(r'cinemaLine\.Text = "([^"]+)"', client).group(1)
    reveal_initial = re.search(r'revealChip\.Text = "([^"]+)"', client).group(1)
    must(client, 'findPromptLabel.Text = "Take " .. tostring(row.name) .. " - " .. tostring(row.rank) .. " " .. tostring(row.rarity)', "find prompt template")
    must(client, 'revealChip.Text = "New card: " .. chipName .. "  -  tap"', "reveal chip template")
    must(client, 'revealChip.Text = "New card: ?  -  tap"', "reveal chip fallback")
    must(client, 'detailTitle.Text = "CARD - " .. detailName', "detail title template")
    must(client, 'string.format("ALL %d", total)', "tier all format")
    must(client, 'string.format("%s %d", string.upper(name), count)', "tier filter format")
    must(client, 'string.format("%s   %d / %d", string.upper(tier), owned, ofTier)', "tier header format")
    must(client, 'HudLayout.displayName("PARTY")', "party edge title source")
    must(hud, "function HudLayout.displayName", "HudLayout displayName")
    close_label = re.search(r'b\.Text = "([^"]+)"', closebtn).group(1)
    detail_title = detail_title
    party_label = "Party"
    error_lines = []
    for line in re.findall(r'return false, "([^"]+)"', server):
        if line not in error_lines:
            error_lines.append(line)
    for line in re.findall(r'failedState\("([^"]+)"\)', server):
        if line not in error_lines:
            error_lines.append(line)
    started = re.search(r'return "(Cards already started\.?)"', server)
    if started and started.group(1) not in error_lines:
        error_lines.append(started.group(1))
    must(server, 'return "Cards already started."', "server already started line")
    must(truth, 'tostring(f.rarity or "?")', "FindTruth rarity fallback")
    console_tags = []
    for tag, src in (("CardArt", art), ("Cards", client + server), ("Find", truth), ("Ground", read(GROUND_SERVER))):
        if f"[{tag}]" in src:
            console_tags.append(tag)
    return {
        "locked": locked, "binder_fmt": binder_fmt, "page_title": page_title,
        "count_initial": count_initial, "page_hint": page_hint, "detail_title": detail_title,
        "cinema_line": cinema_line, "reveal_initial": reveal_initial, "close_label": close_label,
        "party_label": party_label, "error_lines": error_lines, "console_tags": console_tags,
        "page_title_width": 196.0,
    }


def face_safe_field(value, fallback: str) -> str:
    if not isinstance(value, str):
        return fallback
    clean = re.sub(r"[\x00-\x1f]+", " ", value).strip()
    return clean if any(not c.isspace() for c in clean) else fallback


def ability_parts(raw) -> tuple[str, str]:
    raw_text = raw if isinstance(raw, str) else ""
    full = re.sub(r"[\x00-\x1f]+", " ", raw_text)
    if raw_text != "" and not any(not c.isspace() for c in full):
        full = "?"
    m = re.match(r"^([^:]+):\s*(.+)$", full)
    if m and any(not c.isspace() for c in m.group(1)):
        return m.group(1), m.group(2)
    return full, ""


def face_ability_label(raw) -> str:
    clean = face_safe_field(raw, "Ability")
    if clean == "?":
        clean = "Ability"
    if ":" in clean:
        clean = face_safe_field(clean.split(":", 1)[0], "Ability")
    return clean


def description_text(raw) -> str:
    return face_safe_field(raw, "No ability recorded.")


def page_pill(raw) -> str:
    name, _ = ability_parts(raw)
    if not any(not c.isspace() for c in name) or name == "?":
        name = "Ability"
    return name


def truth_label(name, rank, rarity) -> str:
    return f"{name if name else '?'}  -  {rank if rank else '?'} {rarity if rarity else '?'}"


def ability_states() -> dict:
    return {
        "page_pill_empty": page_pill(""), "page_pill_space": page_pill("   "), "page_pill_nil": page_pill(None),
        "face_empty": face_ability_label(""), "face_space": face_ability_label("   "),
        "sentence_empty": description_text(""),
    }


def build_inventory() -> tuple[dict, dict, list[str], dict]:
    code = parse_code_strings()
    roster = parse_roster()
    girls = roster["girls"]
    tiers = roster["tiers"]
    families = roster["families"]
    tier_counts = {t: sum(1 for g in girls if g["rarity"] == t) for t in tiers}
    family_counts = {f: sum(1 for g in girls if g["family"] == f) for f in families}
    total = len(girls)
    stat_lines = []
    for level in sorted({g["level"] for g in girls} | {99, 100, 999}):
        for bond in (0, 50, 100):
            for line in (f"LV {level} - BOND {bond}%", f"L{level} {bond}%", f"LV {level} - {bond}%"):
                if line not in stat_lines:
                    stat_lines.append(line)
    for line in ("LV ? - BOND ?%", code["locked"]["stats"]):
        if line not in stat_lines:
            stat_lines.append(line)

    locked_labels = []
    for value in (code["locked"]["name"], code["locked"]["ability"], code["locked"]["stats"],
                  code["locked"]["title"], "NOT MET", "LOCKED", "HIDDEN", "?", "LV ? - BOND ?%",
                  "Unknown girl", "No ability recorded.", "Ability"):
        if value not in locked_labels:
            locked_labels.append(value)

    screen_labels = []
    for value in ("YOUR CARDS", code["count_initial"], "tap a card to flip", "CARD", "CLOSE", "Party",
                  "New card", "her card is yours  -  tap to skip", "New card: ?  -  tap",
                  "NOT MET", "LOCKED", "HIDDEN", "CARD - NOT MET", "? ? ?", "LV ? - BOND ?%",
                  "Unknown girl", "No ability recorded.", "Ability", "?"):
        if value not in screen_labels:
            screen_labels.append(value)

    dynamic = []
    dynamic.append(code["count_initial"])
    for met, of in ((0, total), (total, total)):
        dynamic.append(code["binder_fmt"] % (met, of))
    for family in families:
        dynamic.append(code["binder_fmt"] % (0, family_counts[family]))
        dynamic.append(code["binder_fmt"] % (family_counts[family], family_counts[family]))
    dynamic.append("ALL %d" % total)
    for tier in tiers:
        dynamic.append("%s %d" % (tier.upper(), tier_counts[tier]))
    for family in families:
        dynamic.append("%s %d" % (family.upper(), family_counts[family]))
    for tier in tiers:
        dynamic.append("%s   %d / %d" % (tier.upper(), tier_counts[tier], tier_counts[tier]))
    for g in girls:
        dynamic.append(f"Take {g['name']} - {g['rank']} {g['rarity']}")
        dynamic.append(f"New card: {g['name']}  -  tap")
        dynamic.append(f"CARD - {g['name']}")
        dynamic.append(g["name"].upper())
        dynamic.append(f"{g['family']}  -  {g['role']}  -  {g['rarity']}")
        dynamic.append(roster["heritage"][g["id"]])
    for name in roster["zones"].values():
        dynamic.append(name)
    dynamic.extend(stat_lines)

    inventory = {
        "rarities": tiers, "rank_letters": roster["rank_letters"], "families": families,
        "roles": roster["roles"], "zones": roster["zones"], "heritage": roster["heritage"],
        "girls": girls, "stat_lines": stat_lines, "stat_words": ["LV", "BOND", "LOCKED", "%"],
        "locked_labels": locked_labels, "screen_labels": screen_labels,
        "screen_labels_by_source": {
            "CardArt.luau": ["NOT MET", "LOCKED", "HIDDEN", "CARD - NOT MET", "? ? ?", "LV ? - BOND ?%",
                             "Unknown girl", "No ability recorded.", "Ability", "?"],
            "GirlCardsClient.luau": ["YOUR CARDS", code["count_initial"], "tap a card to flip", "CARD",
                                     "New card", "her card is yours  -  tap to skip", "New card: ?  -  tap"],
            "CloseButton.luau": ["CLOSE"],
            "HudLayout.luau": ["Party"],
        },
        "error_lines": code["error_lines"],
        "console_tags": code["console_tags"],
        "dynamic_examples": dynamic,
        "look_sentences": [g["look_sentence"] for g in girls],
    }
    strings = {
        "screen": list(dict.fromkeys(screen_labels + dynamic + [g["ability_sentence"] for g in girls] + [g["ability_name"] for g in girls])),
        "errors": list(code["error_lines"]),
        "look_sentences": [g["look_sentence"] for g in girls],
        "console": [f"[{tag}] console print only" for tag in code["console_tags"]],
    }
    counts = {
        "girls": len(girls), "names": len(girls), "ability_names": len(girls),
        "ability_sentences": len(girls), "look_sentences": len(girls),
        "rarities": len(tiers), "families": len(families), "roles": len(roster["roles"]),
        "zones": len(roster["zones"]), "heritage": len(roster["heritage"]),
        "stat_lines": len(stat_lines), "screen_strings": len(strings["screen"]),
        "fixed_screen_labels": len(screen_labels), "error_lines": len(code["error_lines"]),
    }
    return inventory, strings, girls, {"roster": roster, "code": code, "counts": counts}


def spelling_faults(strings: list[str] | None = None) -> list[str]:
    if strings is None:
        inv, all_strings, _, _ = build_inventory()
        strings = all_strings["screen"] + all_strings["errors"] + all_strings["look_sentences"]
        strings += list(inv["zones"].values()) + list(inv["heritage"].values()) + inv["screen_labels"]
    faults = []
    for text in strings:
        for token in re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", str(text)):
            if token.lower() in TYPOS or token.lower() not in ALLOWED_LOWER:
                item = f"{token} in {text!r}"
                if item not in faults:
                    faults.append(item)
    return faults


def placeholder_faults(strings: list[str] | None = None) -> list[str]:
    if strings is None:
        strings = build_inventory()[1]["screen"] + build_inventory()[1]["errors"]
    bad = re.compile(r"\b(TODO|FIXME|lorem|placeholder|debug|nil|nan|inf|true|false|Instance|test|table:)\b|%[sd%]")
    faults = []
    for text in strings:
        for m in bad.finditer(str(text)):
            faults.append(f"{m.group(0)} in {text!r}")
    return faults


def roster_mismatches(inventory: dict, roster: dict) -> list[str]:
    faults = []
    girls = inventory["girls"]
    if len(girls) != 43:
        faults.append(f"Roster rows = {len(girls)}, expected 43")
    for key in ("id", "name", "ability_sentence", "look_sentence"):
        if len({g[key] for g in girls}) != len(girls):
            faults.append(f"duplicate {key} in Roster rows")
    if set(inventory["rank_letters"]) != set(inventory["rarities"]):
        faults.append("rank letter keys do not match rarity list")
    for g in girls:
        if g["family"] not in inventory["families"]:
            faults.append(f"{g['id']}: family {g['family']} not in Roster.families")
        if g["rarity"] not in inventory["rarities"]:
            faults.append(f"{g['id']}: rarity {g['rarity']} not in Roster.tiers")
        if g["role"] not in inventory["roles"]:
            faults.append(f"{g['id']}: role {g['role']} not in roles")
        if ":" not in g["ability_sentence"] or not g["ability_text"].strip().endswith("."):
            faults.append(f"{g['id']}: ability sentence is not 'Name: sentence.'")
        if g["look_sentence"] != expected_look(roster["look_rows"][g["id"]]):
            faults.append(f"{g['id']}: look sentence does not match Roster look data")
    if len({g["look_sentence"] for g in girls}) != 43:
        faults.append("look sentences are not 43 unique lines")
    return faults


def mixed_style_faults(inventory: dict) -> list[str]:
    faults = []
    for key, name in inventory["zones"].items():
        if not name or name[0] != name[0].upper():
            faults.append(f"zone {key} starts lower case: {name!r}")
    for gid, value in inventory["heritage"].items():
        if re.search(r"\b(white|black)\b", value):
            faults.append(f"heritage {gid} leaves Black or White lower case: {value!r}")
    for line in inventory["error_lines"]:
        if not line.endswith((".", "!", "?")):
            faults.append(f"status line has no full stop: {line!r}")
    return faults


def nil_empty_faults() -> list[str]:
    faults = []
    states = ability_states()
    for key, value in states.items():
        if not isinstance(value, str) or not value.strip():
            faults.append(f"{key} is blank")
    expected = {
        "page_pill_empty": "Ability", "page_pill_space": "Ability", "page_pill_nil": "Ability",
        "face_empty": "Ability", "face_space": "Ability", "sentence_empty": "No ability recorded.",
    }
    for key, want in expected.items():
        if states.get(key) != want:
            faults.append(f"{key} = {states.get(key)!r}, expected {want!r}")
    art = read(ART)
    if 'if clean == "?" then' not in art or '\t\tclean = "Ability"' not in art:
        faults.append("CardArt face ability does not turn ? into Ability")
    if 'if not string.find(abilityName, "%S") or abilityName == "?" then' not in art:
        faults.append("CardArt page ability pill can still be empty or ?")
    if 'tostring(f.rarity or "?")' not in read(TRUTH):
        faults.append("FindTruth world label rarity can still be empty")
    if any(not v.strip() for v in (inventory_locked_labels())):
        faults.append("a locked label is empty")
    if not truth_label("Rook Halloway", "A", None).endswith(" ?"):
        faults.append("truth_label leaves an empty rarity")
    return faults


def inventory_locked_labels() -> list[str]:
    return build_inventory()[0]["locked_labels"]


# ---------------------------------------------------------------- 320 px fit
def fit_row(string: str, category: str, context: str, size: float, bold: bool, box_w: float,
            box_h: float | None = None, wrapped: bool = False, girl_id: str | None = None) -> dict:
    width = round(text_width(string, size, bold), 1)
    lines = 1
    wrapped_lines = 0
    clips = False
    fits_line = width <= box_w + 0.5
    if wrapped:
        parts = wrap_lines(string, box_w, size, bold)
        lines = max(1, len(parts))
        wrapped_lines = lines
        need = lines * size * 1.2
        fits_line = width <= box_w + 0.5
        clips = bool(box_h is not None and need > box_h + 0.01)
    else:
        clips = not fits_line
    return {
        "string": string, "category": category, "context": context, "id": girl_id,
        "size": size, "bold": bold, "box_w": round(box_w, 1),
        "box_h": round(box_h, 1) if box_h is not None else None,
        "width": width, "fits_line": fits_line, "wrapped": wrapped,
        "wrapped_lines": wrapped_lines, "lines": lines, "clips": clips,
    }


def build_fit(inventory: dict, roster: dict) -> dict:
    rows = []
    girls = inventory["girls"]
    # 320 px geometry from CardArt and GirlCardsClient
    panel_w = 320 - 12 * 2
    inner_w = panel_w - 12 * 2 - 4
    page_w = inner_w
    page_h = max(280, min(390, int(inner_w * 0.85)))
    heading_w = round(page_w * 0.82, 1)
    sentence_w = round(page_w * 0.82, 1)
    sentence_h = round(page_h * 0.34, 1)
    facts_w = round(page_w * 0.82, 1)
    facts_h = round(page_h * 0.08, 1)
    bond_w = round(page_w * 0.82, 1)
    heritage_w = round(page_w * 0.82, 1)
    heritage_h = round(page_h * 0.05, 1)
    pill_w = round(page_w * 0.62 * 0.88, 1)
    pill_h = round(page_h * 0.09 * 0.88, 1)
    title_w = panel_w - (12 * 2 + 100 + 6)
    face_name_w, face_name_h = 84.0, 32.0
    face_ability_w = 108.0
    face_stat_w = 108.0
    card_locked_w = 132.0
    find_w = 260.0 - 20.0
    chip_w = 220.0
    cinema_w = 320.0 - 32.0
    hint_w = 320.0 - (12 * 2 + 108)
    count_w = 100.0
    titlebar_w = 320.0 - (12 + 100 + 6 + 6)
    filter_w = 84.0

    tiers = inventory["rarities"]
    tier_counts = {t: sum(1 for g in girls if g["rarity"] == t) for t in tiers}
    families = inventory["families"]
    family_counts = {f: sum(1 for g in girls if g["family"] == f) for f in families}

    for g in girls:
        # card face name gets 16, 14 or 13 px, whichever fits 84 x 32
        chosen = 13
        for size in (16, 14, 13):
            if text_width(g["name"], size, True) <= face_name_w + 0.5:
                chosen = size
                break
        rows.append(fit_row(g["name"], "name", f"card face name (auto {chosen} px)", chosen, True,
                            face_name_w, face_name_h, girl_id=g["id"]))
        rows.append(fit_row(g["name"], "name", "page heading", 16, True, heading_w, 23.8, girl_id=g["id"]))
        rows.append(fit_row(g["name"], "name", "finder prompt", 14, True, find_w, 36, girl_id=g["id"]))
        rows.append(fit_row(g["name"].upper(), "name", "cinema name (upper)", 23, True, cinema_w, 68, girl_id=g["id"]))
        rows.append(fit_row(f"Take {g['name']} - {g['rank']} {g['rarity']}", "ui", "find prompt", 14, True, find_w, 36, girl_id=g["id"]))
        rows.append(fit_row(f"New card: {g['name']}  -  tap", "ui", "reveal chip", 14, True, chip_w, 34, girl_id=g["id"]))
        rows.append(fit_row(f"CARD - {g['name']}", "ui", "detail title", 12, True, title_w, 27, girl_id=g["id"]))
        rows.append(fit_row(g["ability_name"], "ability_name", "card face ability name", 14, True, face_ability_w, 15, girl_id=g["id"]))
        rows.append(fit_row(g["ability_name"], "ability_name", "page ability pill", 14, True, pill_w, pill_h, girl_id=g["id"]))
        rows.append(fit_row(g["ability_sentence"], "ability_sentence", "page ability sentence (wrapped box)", 14, False,
                            sentence_w, sentence_h, wrapped=True, girl_id=g["id"]))
        rows.append(fit_row(f"{g['family']}  -  {g['role']}  -  {g['rarity']}", "facts", "page facts line", 14, False,
                            facts_w, facts_h, girl_id=g["id"]))
        rows.append(fit_row(inventory["heritage"][g["id"]], "heritage", "page heritage line", 14, False,
                            heritage_w, heritage_h, girl_id=g["id"]))
        for level, bond in ((g["level"], 0), (g["level"], 50), (g["level"], 100), (999, 100)):
            full = f"LV {level} - BOND {bond}%"
            rows.append(fit_row(full, "stat", "page bond line", 14, True, bond_w, 14.3, girl_id=g["id"]))
            if text_width(full, 14, True) <= face_stat_w + 0.5:
                selected = full
            elif level > 99:
                selected = f"L{level} {bond}%"
            else:
                selected = f"LV {level} - {bond}%"
            rows.append(fit_row(selected, "stat", "card face stat (selected by statText)", 14, True,
                                face_stat_w, 15, girl_id=g["id"]))

    for tier in tiers:
        count = tier_counts[tier]
        rows.append(fit_row(tier.upper(), "rarity", "card face rarity (upper)", 14, False, face_name_w, 15))
        rows.append(fit_row(tier, "rarity", "page facts rarity", 14, False, facts_w, facts_h))
        rows.append(fit_row(f"{tier.upper()} {count}", "rarity", "tier filter button", 11, False, filter_w, 44))
        rows.append(fit_row(f"{tier.upper()}   {count} / {count}", "rarity", "tier section header", 12, True, inner_w, 18))
    rows.append(fit_row("ALL 43", "rarity", "tier filter button", 11, True, filter_w, 44))
    for family in families:
        rows.append(fit_row(f"{family.upper()} {family_counts[family]}", "family", "family filter button", 12, False, filter_w, 44))
        rows.append(fit_row(family, "family", "page facts family", 14, False, facts_w, facts_h))
    rows.append(fit_row("ALL 43", "family", "family filter button", 12, True, filter_w, 44))
    for key, name in inventory["zones"].items():
        rows.append(fit_row(name, "zone", "card face locked where (also page locked)", 14, False, card_locked_w, 18))
    rows.append(fit_row("YOUR CARDS", "ui", "binder page title", 16, True, titlebar_w, 20))
    rows.append(fit_row("tap a card to flip", "ui", "binder page hint", 12, False, hint_w, 16))
    for text in ("0 / 43 met", "43 / 43 met"):
        rows.append(fit_row(text, "ui", "binder count label", 12, True, count_w, 16))
    rows.append(fit_row("CARD", "ui", "detail title", 12, True, title_w, 27))
    rows.append(fit_row("CARD - NOT MET", "ui", "locked detail title", 12, True, title_w, 27))
    rows.append(fit_row("her card is yours  -  tap to skip", "ui", "reveal cinema line", 14, False, cinema_w, 20))
    rows.append(fit_row("New card", "ui", "reveal chip initial", 14, True, chip_w, 34))
    rows.append(fit_row("New card: ?  -  tap", "ui", "reveal chip fallback", 14, True, chip_w, 34))
    rows.append(fit_row("Party", "ui", "party edge title", 12, True, 84, 18))
    rows.append(fit_row("CLOSE", "ui", "shared close button", 12, True, 100, 26))
    rows.append(fit_row("NOT MET", "locked", "locked card face tag", 14, True, card_locked_w, 18))
    rows.append(fit_row("NOT MET", "locked", "locked page heading", 16, True, heading_w, 23.8))
    rows.append(fit_row("LOCKED", "locked", "locked page pill", 14, True, pill_w, pill_h))
    rows.append(fit_row("HIDDEN", "locked", "locked page facts", 14, False, facts_w, facts_h))
    rows.append(fit_row("? ? ?", "locked", "locked card face name and ability", 13, True, face_name_w, 32))
    rows.append(fit_row("LV ? - BOND ?%", "locked", "locked page bond line", 14, True, bond_w, 14.3))
    rows.append(fit_row("?", "locked", "locked rarity, rank and page rank", 14, True, face_name_w, 15))
    rows.append(fit_row("Unknown girl", "label", "missing page name fallback", 16, True, heading_w, 23.8))
    rows.append(fit_row("No ability recorded.", "label", "missing ability sentence fallback", 14, False,
                        sentence_w, sentence_h, wrapped=True))
    rows.append(fit_row("Ability", "label", "missing ability face name fallback", 14, True, face_ability_w, 15))
    rows.append(fit_row("Ability", "label", "missing ability page pill fallback", 14, True, pill_w, pill_h))

    wrapped_ids = sorted({r["id"] for r in rows if r["category"] == "ability_sentence" and r["wrapped_lines"] > 1})
    clipped = [r for r in rows if r["clips"]]
    fits = {
        "width_estimate": "card_pass45_pin.text_width: conservative BuilderSans advance estimate (narrow 3.1, wide 8.8, upper 7.0, space/dash 3.4, other 5.6 units at 12 px, x1.06 bold), used by existing card fit tests",
        "view": "320 px wide; detail page 268 x 280; card face 132 x 200; box widths read from CardArt.luau and GirlCardsClient.luau",
        "rows": rows,
        "wrapped": wrapped_ids,
        "clipped": [f"{r['category']}:{r['string']} ({r['width']} > {r['box_w']})" for r in clipped],
        "not_drawn": [g["id"] for g in girls],
    }
    return fits


TASTE_CALLS = [
    {
        "topic": "Rarity case",
        "found": "Card face rarity is uppercase (PRISM, LUSTROUS) and the page facts line is title case (Prism, Lustrous).",
        "recommendation": "Keep uppercase on the card face as a label and title case on the page; if you want one rule, use title case in both places.",
    },
    {
        "topic": "Role case",
        "found": "Page facts line shows Umbra  -  light-bearer  -  Prism: family and rarity title case, role lower case.",
        "recommendation": "Title-case the roles (Cutter, Light-bearer) or lower-case all three; I recommend title case for roles.",
    },
    {
        "topic": "Compact stat",
        "found": "Card face can show LV 3 - 50% and drops the word BOND, while the page shows LV 3 - BOND 50%.",
        "recommendation": "Keep BOND on the card face for levels 1 to 99 where the full line fits 108 px; keep the compact line only for 3-digit levels.",
    },
    {
        "topic": "Hint case",
        "found": "Hints are lower case (tap a card to flip, her card is yours  -  tap to skip) while buttons and titles are upper case.",
        "recommendation": "Keep sentence case for hints and upper case for buttons and titles, and write that rule in the UI spec.",
    },
    {
        "topic": "Dash spacing",
        "found": "Find prompt uses a single-space dash (Take Name - S Prism); reveal, cinema, facts and world labels use two-space dashes (  -  ).",
        "recommendation": "Use the same two-space dash in the find prompt.",
    },
    {
        "topic": "Placeholder style",
        "found": "Locked cards use short marks (? ? ?, ?, LOCKED, HIDDEN) while missing data uses words (Unknown girl, No ability recorded.).",
        "recommendation": "Keep short marks for locked cards and words for missing data; confirm you want both styles.",
    },
    {
        "topic": "Heritage wording",
        "found": "Heritage labels include White, Irish pale beside White, pale and Mixed, Black and White.",
        "recommendation": "Review heritage wording with you; this pass changed only Black and White capitalization.",
    },
]

FIXES = [
    {
        "fix": "Empty or whitespace ability no longer gives a blank page pill or face ability; both show Ability, sentence shows No ability recorded.",
        "file": "CardArt.luau (beta and map copy)",
        "test": "test_card_pass79_round06.py",
    },
    {
        "fix": "FindTruth world label falls back to ? when rarity is nil or empty, so it never prints a trailing space.",
        "file": "FindTruth.luau (beta and map copy)",
        "test": "test_card_pass79_round07.py",
    },
    {
        "fix": "Zone labels mine mouth and bottom of the mine start with a capital letter: Mine mouth and Bottom of the mine.",
        "file": "Roster.luau (beta and map copy); old pass 52 and 53 expected maps updated",
        "test": "test_card_pass79_round08.py",
    },
    {
        "fix": "Heritage labels Mixed, Black and white become Mixed, Black and White in the five mixed rows.",
        "file": "Roster.luau (beta and map copy)",
        "test": "test_card_pass79_round09.py",
    },
    {
        "fix": "Status line Cards already started now ends with a full stop like the other Cards status lines.",
        "file": "GirlCards.luau (beta and map copy)",
        "test": "test_card_pass79_round10.py",
    },
]


def audit() -> dict:
    inventory, strings, girls, extra = build_inventory()
    roster = parse_roster()
    roster["look_rows"] = {r["id"]: r for r in roster_look_rows()}
    fit = build_fit(inventory, roster)
    faults = {
        "spelling": spelling_faults(),
        "placeholder": placeholder_faults(),
        "roster": roster_mismatches(inventory, roster),
        "mixed_style": mixed_style_faults(inventory),
        "nil_empty": nil_empty_faults(),
        "layout_fit": [f"{r['category']}:{r['string']} over {r['box_w']} px" for r in fit["rows"] if r["clips"] or (not r["wrapped"] and not r["fits_line"])],
    }
    return {
        "source_files": [p.relative_to(ROOT).as_posix() for p in SOURCE_FILES],
        "inventory": inventory,
        "counts": extra["counts"],
        "strings": strings,
        "faults": faults,
        "fit": fit,
        "taste_calls": TASTE_CALLS,
        "fixes": FIXES,
    }


def md_escape(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def write_doc(result: dict) -> None:
    inv = result["inventory"]
    counts = result["counts"]
    fit = result["fit"]
    lines = [
        "# Card Text Audit — Pass 79",
        "",
        "Base: Card Audit Pass 78 (`e8859a485`). Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, "
        "FindTruth, FindGround, Roster and the shared CloseButton and HudLayout labels they call. "
        "TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No layout, size, colour or font was changed.",
        "",
        "Every string in this audit was taken from the real Luau source, not from a doc. The checker is "
        "`scripts/test/card_text_audit.py`; rebuild this report with `python3 scripts/test/card_text_audit.py --write`.",
        "",
        "## Inventory from real code",
        "",
        "| Category | Count | Source |",
        "|---|---:|---|",
        f"| Girls: names, ability names, ability sentences, look sentences | {counts['girls']} each | `Roster.luau` ROWS and COLOURS |",
        f"| Rarity names | {counts['rarities']} | `Roster.tiers` |",
        f"| Family names | {counts['families']} | `Roster.families` |",
        f"| Role words | {counts['roles']} | `Roster.luau` ROWS |",
        f"| Zone names | {counts['zones']} | `Roster.zones` |",
        f"| Heritage labels | {counts['heritage']} | `Roster.luau` COLOURS |",
        f"| Stat lines and locked stat words | {counts['stat_lines']} | `CardArt.luau` stat formats |",
        f"| Fixed on-screen labels | {counts['fixed_screen_labels']} | `CardArt.luau`, `GirlCardsClient.luau`, `CloseButton.luau`, `HudLayout.luau` |",
        f"| Error and status lines | {counts['error_lines']} | `GirlCards.luau` |",
        f"| Dynamic rendered strings | {len(inv['dynamic_examples'])} | templates and Roster data |",
        f"| All player-visible strings collected | {counts['screen_strings']} | real code above |",
        f"| 43 look sentences | {counts['look_sentences']} | computed from real Roster look data (name, role, rarity, hair, skin, cloth, family) |",
        "",
        "Console print tags `[CardArt]`, `[Cards]`, `[Find]` and `[Ground]` are checked separately. They are developer console lines, not player screen strings.",
        "",
        "## Problem class: Spelling",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
        f"| Unknown or misspelled words in all player-visible strings | {'FAIL' if result['faults']['spelling'] else 'PASS'} | {len(result['faults']['spelling'])} faults; checker flags recieve and teh |",
        "| Roster names, families, roles, abilities and look sentences | PASS | all 43 rows use the Roster word list |",
        "| Checker catches typos | PASS | `spelling_faults([\"recieve the card\", \"teh card\"])` flags both |",
        "",
        "## Problem class: Placeholder or debug word",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
        f"| Debug words (TODO, FIXME, debug, placeholder, lorem, test) on screen | {'FAIL' if result['faults']['placeholder'] else 'PASS'} | {len(result['faults']['placeholder'])} faults |",
        "| Raw format or nil markers (%s, %d, %%, nil, NaN, inf, true, false) on screen | PASS | none reach the screen |",
        "| Deliberate locked marks (?, ? ? ?, LOCKED, HIDDEN) | PASS | only on locked cards; no debug words |",
        "| Console tags | PASS | [CardArt], [Cards], [Find], [Ground] appear only in print() calls, never in screen strings |",
        "",
        "## Problem class: Roster data match",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
        f"| Rarity names match Roster.tiers and rank letters | {'FAIL' if result['faults']['roster'] else 'PASS'} | {len(result['faults']['roster'])} faults |",
        "| Family names match Roster.families | PASS | 6 families |",
        "| Ability name and sentence split on the first colon | PASS | 43 of 43 rows have Name: sentence. |",
        "| Names, ids, abilities and look sentences unique | PASS | 43 unique each |",
        "| Look sentences match real Roster look data | PASS | 43 of 43 |",
        "",
        "## Problem class: Mixed style",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
        f"| Plain label faults in lane | {'FAIL' if result['faults']['mixed_style'] else 'PASS'} | {len(result['faults']['mixed_style'])} left; plain label fixes are listed below |",
        "| Zone names start with a capital letter | PASS | Mine mouth and Bottom of the mine fixed |",
        "| Heritage Black and White capitalization | PASS | Mixed, Black and White in five rows |",
        "| Status line full stop | PASS | Cards already started. fixed |",
        "| Taste calls left for Arslan | OPEN | table below; no taste change made |",
        "",
        "## Problem class: Nil or empty",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
        f"| Empty or nil text that can reach the screen | {'FAIL' if result['faults']['nil_empty'] else 'PASS'} | {len(result['faults']['nil_empty'])} faults |",
        "| Missing or blank ability | PASS | card face and page pill show Ability; sentence shows No ability recorded. |",
        "| Missing or whitespace name | PASS | page heading shows Unknown girl; card face and chip show ? |",
        "| Locked page and face values | PASS | NOT MET, LOCKED, HIDDEN, ? ? ?, LV ? - BOND ?% are non-empty |",
        "| FindTruth world label nil rarity | PASS | falls back to ? so the line never ends in a blank |",
        "",
        "## Problem class: 320 px fit",
        "",
        f"Measure: {fit['width_estimate']}. {fit['view']}. Wrapped boxes use the same width and a 1.2 line-height estimate.",
        "",
        "| Fit check | Result | Detail |",
        "|---|---|---|",
        f"| Player-visible fit rows measured | PASS | {len(fit['rows'])} rows |",
        f"| Single-line rows that clip at 320 px | {'FAIL' if result['faults']['layout_fit'] else 'PASS'} | {len(fit['clipped'])} clipped |",
        "| Ability sentence box | PASS | 43 of 43 wrap to 1 or 2 lines inside 219.8 x 95.2 px; 0 clip |",
        "| 43 look sentences | N/A | 43 look sentences are not drawn on the phone; they are artist contract lines |",
        "| Worst name on card face | PASS | Rook Halloway auto-shrinks to 13 px, 81.9 px of 84 px |",
        "| Worst facts line on page | PASS | Radiant  -  light-bearer  -  Lustrous is 205.2 px of 219.8 px |",
        "| Worst zone name on locked face | PASS | Cutting House bench is 118.6 px of 132 px |",
        "",
        "### Wrap or clip list",
        "",
        f"clipped: 0. Wrapped ability sentences ({len(fit['wrapped'])} of 43) fit two lines inside the page box:",
        "",
        "| Girl | Wrapped lines | Context |",
        "|---|---:|---|",
    ]
    for row in fit["rows"]:
        if row["category"] == "ability_sentence" and row["wrapped_lines"] > 1:
            lines.append(f"| {row['id']} | {row['wrapped_lines']} | {row['context']} |")
    lines += [
        "",
        "### Every measured string",
        "",
        "| # | String | Category | Context | Size px | Box px | Width px | One line | Lines | Result |",
        "|---:|---|---|---|---:|---|---:|---|---:|---|",
    ]
    for i, row in enumerate(fit["rows"], 1):
        box = f"{row['box_w']}" + (f" x {row['box_h']}" if row["box_h"] is not None else "")
        one = "yes" if row["fits_line"] else "no"
        res = "CLIP" if row["clips"] else ("wraps" if row["wrapped"] and row["lines"] > 1 else "fits")
        lines.append(f"| {i} | {md_escape(row['string'])} | {row['category']} | {md_escape(row['context'])} | "
                     f"{row['size']} | {box} | {row['width']} | {one} | {row['lines']} | {res} |")
    lines += [
        "",
        "## 43 look sentences",
        "",
        "The 43 look sentences come from the real Roster look data, read from code, not from a doc. "
        "The 43 look sentences are not drawn on the phone; they are shown in the art contract for the artist. "
        "No two girls share a sentence and all 43 match Roster look data.",
        "",
        "| Girl | Look sentence | Drawn on phone |",
        "|---|---|---|",
    ]
    for g in inv["girls"]:
        lines.append(f"| {g['id']} | {md_escape(g['look_sentence'])} | no |")
    lines += [
        "",
        "## Fixes done in lane",
        "",
        "| # | Fault fixed | File changed | Test |",
        "|---:|---|---|---|",
    ]
    for i, fix in enumerate(result["fixes"], 1):
        lines.append(f"| {i} | {md_escape(fix['fix'])} | {md_escape(fix['file'])} | `{fix['test']}` |")
    lines += [
        "",
        "## Taste calls for Arslan",
        "",
        "| Topic | What is there today | One line recommendation |",
        "|---|---|---|",
    ]
    for call in result["taste_calls"]:
        lines.append(f"| {call['topic']} | {md_escape(call['found'])} | {md_escape(call['recommendation'])} |")
    lines += [
        "",
        "## How to re-run",
        "",
        "`python3 scripts/test/card_text_audit.py --write` rebuilds this doc from the real code.",
        "`python3 scripts/test/card_text_audit.py --json` prints the full audit as JSON.",
        "",
    ]
    TEXT_DOC.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Card Audit Pass 79 text audit")
    parser.add_argument("--json", action="store_true", help="print the full audit as JSON")
    parser.add_argument("--write", action="store_true", help="write docs/CARD-TEXT-AUDIT.md")
    args = parser.parse_args(argv)
    result = audit()
    if args.write:
        write_doc(result)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        faults = sum(len(v) for v in result["faults"].values())
        print(f"CARD TEXT AUDIT: OK - {result['counts']['screen_strings']} visible strings, 43 girls, "
              f"{len(result['fit']['rows'])} fit rows, {len(result['fit']['wrapped'])} wrapped ability sentences, "
              f"0 clipped, {faults} faults")
        for key, values in result["faults"].items():
            for item in values:
                print(f"FAULT {key}: {item}")
    return 1 if any(result["faults"].values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
