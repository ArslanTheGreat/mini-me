"""Shared reads, audit cache and 20 round checks for Card Audit Pass 81 (drawn fallback card)."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ROSTER, ART, MAP_ART, roster_rows  # noqa: E402
from card_pass49_pin import contrast  # noqa: E402
from card_pass64_pin import family_colours, family_crests, card_rank_colours, roster_rank_map  # noqa: E402

MAP_ROSTER = ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"
DOC = ROOT / "docs" / "CARD-FALLBACK-AUDIT.md"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS81.md"
CAPTURES = ROOT / "captures" / "card-audit-pass81"
AUDIT = HERE / "card_fallback_audit.py"
SHIM = HERE / "card_fallback_shim.luau"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BUCK = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
PROGRESS = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
CONTRACT = ROOT / "docs" / "CARD-ART-CONTRACT.md"
CARD_ART_BETA = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
CARD_ART_MAP = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"

# Protected files and the pass 80 base hashes. CardArt is the only source allowed to change in Pass 81.
PROTECTED_HASHES = {
    "projects/hidden-gems-beta/src/shared/Roster.luau": "3c3c53c21d9e0388",
    "projects/hidden-gems/Shared/Roster.luau": "3c3c53c21d9e0388",
    "projects/hidden-gems-beta/src/server/GirlCards.luau": "1cabb21acfe1ca1e",
    "projects/hidden-gems/Server/GirlCards.luau": "1cabb21acfe1ca1e",
    "projects/hidden-gems-beta/src/server/FindTruth.luau": "5501aecdcd704217",
    "projects/hidden-gems/Server/FindTruth.luau": "5501aecdcd704217",
    "projects/hidden-gems-beta/src/server/FindGround.luau": "4142dcac57450abc",
    "projects/hidden-gems/Server/FindGround.luau": "4142dcac57450abc",
    "projects/hidden-gems-beta/src/shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems/Shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems-beta/src/shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems/Shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau": "3a55f902fdc2262a",
    "projects/hidden-gems/Shared/PickaxeJuice.luau": "3a55f902fdc2262a",
    "projects/hidden-gems-beta/src/shared/GemkinData.luau": "651284ce4ed0a23f",
    "projects/hidden-gems/Shared/GemkinData.luau": "ab9a710026aa1fd0",
    "projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau": "8182e6855ec3d0bd",
    "projects/hidden-gems/Shared/GemkinGuidebook.luau": "8182e6855ec3d0bd",
    "projects/hidden-gems-beta/src/shared/GemkinMining.luau": "a0937c038214a3dd",
    "projects/hidden-gems-beta/src/shared/GemkinPools.luau": "23c33267e543d457",
    "projects/hidden-gems/Shared/GemkinPools.luau": "41b5050610dd501c",
    "projects/hidden-gems-beta/src/shared/CloseButton.luau": "91200f775613ffc0",
    "projects/hidden-gems/Shared/CloseButton.luau": "91200f775613ffc0",
    "projects/hidden-gems-beta/src/shared/HudLayout.luau": "ffa0c3ee62ca22f3",
    "projects/hidden-gems/Shared/HudLayout.luau": "ffa0c3ee62ca22f3",
    "docs/CARD-ART-CONTRACT.md": "3fce38dbfc778223",
}

_AUDIT_CACHE = None


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def audit_result() -> dict:
    global _AUDIT_CACHE
    if _AUDIT_CACHE is None:
        spec = importlib.util.spec_from_file_location("card_fallback_audit_pass81", AUDIT)
        module = importlib.util.module_from_spec(spec)
        sys.modules["card_fallback_audit_pass81"] = module
        spec.loader.exec_module(module)
        _AUDIT_CACHE = module.audit()
    return _AUDIT_CACHE


def before_after() -> tuple[dict, dict]:
    before = json.loads(read(CAPTURES / "drawn-before.json"))
    after = json.loads(read(CAPTURES / "drawn-after.json"))
    return before, after


def ubox(ud: str) -> tuple[float, float]:
    _, x, _, y = (float(v) for v in ud.split(":"))
    return x, y


def round01(t) -> None:
    t.assertTrue(DOC.is_file(), "docs/CARD-FALLBACK-AUDIT.md must exist")
    doc = read(DOC)
    rows = roster_rows()
    t.assertEqual(len(rows), 43)
    t.assertIn("TEST ONLY", doc)
    t.assertIn("| Girl | Rarity, rank and colour | Family, crest and colour |", doc)
    for row in rows:
        t.assertIn(f"`{row['id']}` {row['name']}", doc)
    table_rows = [ln for ln in doc.splitlines() if ln.startswith("| `")]
    t.assertEqual(len(table_rows), 43, "one table row for each of the 43 girls")
    t.assertIn("Marks", doc)
    t.assertIn("Text", doc)


def round02(t) -> None:
    t.assertTrue(DOC.is_file(), "docs/CARD-FALLBACK-AUDIT.md must exist")
    result = audit_result()
    t.assertEqual(result["count"], 43)
    s = result["summary"]
    t.assertEqual(s["girls"], 43)
    t.assertEqual(s["drawn"], 43)
    t.assertEqual(len(list(CARD_ART_BETA.glob("*.jpg"))), 0)
    t.assertTrue(Path(result["luau"]).is_file(), "real Luau binary used")
    rows = {r["id"]: r for r in roster_rows()}
    for g in result["girls"]:
        r = rows[g["id"]]
        t.assertTrue(g["hidden_old_crest"], g["id"])
        t.assertEqual(g["texts"]["name"], r["name"], g["id"])
        t.assertEqual(g["texts"]["rarity"], r["rarity"].upper(), g["id"])
        t.assertEqual(g["texts"]["rank"], roster_rank_map()[r["rarity"]], g["id"])
        t.assertTrue(g["texts"]["ability"], g["id"])
        t.assertTrue(g["texts"]["stats"].startswith("LV "), g["id"])


def round03(t) -> None:
    result = audit_result()
    t.assertEqual(result["summary"]["visible_crest"], 43)
    t.assertEqual(result["summary"]["crest_exact"], 43)
    fams = family_colours()
    for g in result["girls"]:
        t.assertTrue(g["visible_crest"], g["id"])
        t.assertTrue(g["crest_exact"], g["id"])
        t.assertEqual(g["crest_colour"], fams[g["family"]], g["id"])
        t.assertTrue(g["hidden_old_crest"], g["id"])
    art = read(ART)
    t.assertIn("crest(hero, g.crest, g.familyColour", art)
    t.assertIn("crest(art, g.crest, g.familyColour, 0.14)", art)


def round04(t) -> None:
    result = audit_result()
    t.assertEqual(result["summary"]["family_colour_visible"], 43)
    for g in result["girls"]:
        t.assertTrue(g["family_colour_visible"], g["id"])
        t.assertEqual(g["family_colour"], family_colours()[g["family"]], g["id"])
        t.assertEqual(g["family_crest"], family_crests()[g["family"]], g["id"])
        t.assertEqual(g["rank_colour"], card_rank_colours()[g["rarity"]], g["id"])
    art = read(ART)
    for rarity, rgb in card_rank_colours().items():
        t.assertRegex(art, rf"{rarity} = \{{ rank = \"[A-Z]+\", colour = Color3\.fromRGB\({rgb[0]}, {rgb[1]}, {rgb[2]}\)")
    t.assertIn("Roster.familyColour = {", read(ROSTER))


def round05(t) -> None:
    result = audit_result()
    t.assertEqual(result["summary"]["letters_ok"], 43)
    rows = {r["id"]: r for r in roster_rows()}
    for g in result["girls"]:
        t.assertTrue(g["letter_ok"], g["id"])
        t.assertEqual(g["letter"], rows[g["id"]]["name"][0].upper(), g["id"])
    art = read(ART)
    t.assertIn("function CardArt.heroLetter", art)
    t.assertIn("CardArt.heroLetter(displayName)", art)
    t.assertIn('line(hero, "Hero letter"', art)
    helper = art[art.index("function CardArt.heroLetter"):art.index("local function faceRarityLabel")]
    t.assertIn("faceSafeField(value, \"?\")", helper)
    t.assertIn("string.upper", helper)
    t.assertIn("string.sub", helper)


def round06(t) -> None:
    result = audit_result()
    art = read(ART)
    draw = art[art.index("function CardArt.draw("):art.index("function CardArt.page(")]
    t.assertIn('line(hero, "Hero letter", 106, 4, 18, 18, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, CardArt.heroLetter(displayName), true)', draw)
    t.assertIn("heroLetterLabel.BackgroundColor3 = TITLE_BAR_INK", draw)
    t.assertIn("heroLetterLabel.BackgroundTransparency = 0", draw)
    t.assertIn("heroLetterLabel.ZIndex = 26", draw)
    t.assertIn("heroLetterLabel.TextStrokeColor3 = TITLE_BAR_INK", draw)
    t.assertIn("letterEdge.Color = rank.colour", draw)
    for g in result["girls"]:
        x, y = ubox(g["letter_pos"])
        w, h = ubox(g["letter_size"])
        t.assertGreaterEqual(x, 100, g["id"])
        t.assertLessEqual(x + w, 128, g["id"])
        t.assertGreaterEqual(y, 0, g["id"])
        t.assertLessEqual(y + h, 112, g["id"])
        t.assertLess(y + h, 114, "monogram stays in HERO, clear of DATA")
    for font in re.findall(r"Enum\.Font\.(\w+)", art):
        t.assertTrue(font.startswith("BuilderSans"), font)


def round07(t) -> None:
    t.assertTrue(DOC.is_file(), "docs/CARD-FALLBACK-AUDIT.md must exist")
    result = audit_result()
    for g in result["girls"]:
        t.assertGreaterEqual(g["text_min_contrast"], 4.5, g["id"])
        t.assertTrue(g["name_full"], g["id"])
        t.assertEqual(g["texts"]["name"], g["name"], g["id"])
        t.assertNotIn("...", g["texts"]["name"], g["id"])
        t.assertIn(g["texts"]["name_size"], (16, 14, 13), g["id"])
        t.assertGreaterEqual(g["texts"]["name_size"], 13, g["id"])
    t.assertEqual({g["id"]: g for g in result["girls"]}["rook"]["texts"]["name_size"], 13)
    t.assertEqual(result["summary"]["text_min"] >= 4.5, True)
    art = read(ART)
    t.assertIn("CardArt.HERO_NAME = { x = 10, y = 3, w = 84, h = 32 }", art)
    t.assertIn("CardArt.HERO_RANK = { x = 98, y = 4, w = 20, h = 20 }", art)
    t.assertLess(10 + 84, 98, "name row and rank badge do not overlap")


def round08(t) -> None:
    result = audit_result()
    for g in result["girls"]:
        t.assertIsNotNone(g["eye_edge_contrast"], g["id"])
        t.assertIsNotNone(g["mouth_edge_contrast"], g["id"])
        t.assertGreaterEqual(g["eye_edge_contrast"], 3.0, g["id"])
        t.assertGreaterEqual(g["mouth_edge_contrast"], 3.0, g["id"])
    art = read(ART)
    for token in ('"Eye edge"', '"Hero eye edge"', '"Mouth edge"', '"Hero mouth edge"', "CardArt.edgeOf("):
        t.assertIn(token, art)


def round09(t) -> None:
    result = audit_result()
    for g in result["girls"]:
        for key in ("hair_edge_contrast", "collar_edge_contrast", "fringe_edge_contrast"):
            t.assertIsNotNone(g[key], (g["id"], key))
            t.assertGreaterEqual(g[key], 3.0, (g["id"], key))
    art = read(ART)
    for token in ('"Hero hair back"', '"Hero collar"', '"Hero hair fringe"', '"Hero hair side"', '"Hero hair tie"', '"Hero braid"'):
        t.assertIn(token, art)
    t.assertGreaterEqual(art.count("CardArt.edgeStroke("), 8, "both portraits outline hair and trim")


def round10(t) -> None:
    result = audit_result()
    t.assertEqual(result["summary"]["edges_ok"], 43)
    for g in result["girls"]:
        t.assertTrue(g["edge_nodes_ok"], g["id"])
    art = read(ART)
    t.assertIn("function CardArt.edgeOf(colour)", art)
    body = art[art.index("function CardArt.edgeOf(colour)"):art.index("function CardArt.edgeStroke")]
    t.assertIn("FRAME_INK", body)
    t.assertIn("PAPER", body)
    t.assertIn("0.2126", body)
    t.assertIn("0.7152", body)
    t.assertIn("0.0722", body)
    t.assertNotIn("Color3.fromRGB", body, "edgeOf picks existing stone inks only, no new colour")


def round11(t) -> None:
    result = audit_result()
    t.assertEqual(result["duplicates"], [])
    names = [g["name"] for g in result["girls"]]
    t.assertEqual(len(set(names)), 43)
    pairs = {(p["a"], p["b"]) for p in result["near_pairs"]}
    for pair in [("bess", "greta"), ("lune", "anwe"), ("tavi", "kit"), ("hild", "letty"), ("nan", "june")]:
        t.assertIn(pair, pairs)
    by_id = {g["id"]: g for g in result["girls"]}
    for a, b in pairs:
        t.assertNotEqual(by_id[a]["letter"], by_id[b]["letter"], (a, b))
        t.assertNotEqual(by_id[a]["name"], by_id[b]["name"], (a, b))


def round12(t) -> None:
    t.assertTrue(DOC.is_file())
    result = audit_result()
    t.assertEqual(result["summary"]["names_full"], 43)
    for g in result["girls"]:
        t.assertTrue(g["name_full"], g["id"])
        t.assertNotIn("...", g["texts"]["name"], g["id"])
    by_name = {g["id"]: g for g in result["girls"]}
    t.assertEqual(by_name["rook"]["texts"]["name_size"], 13)
    t.assertLessEqual(len(by_name["rook"]["texts"]["name"]), 20)
    doc = read(DOC)
    t.assertIn("no dots", doc.lower())


def round13(t) -> None:
    t.assertTrue(DOC.is_file() or REPORT.is_file())
    result = audit_result()
    t.assertEqual(result["summary"]["scale132"], [1.0])
    t.assertEqual(result["summary"]["scale264"], [2.0])
    for g in result["girls"]:
        t.assertEqual(g["scale132"], 1.0, g["id"])
        t.assertEqual(g["scale264"], 2.0, g["id"])
    art = read(ART)
    t.assertIn("scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))", art)


def round14(t) -> None:
    t.assertTrue(REPORT.is_file(), "Pass 81 report must exist")
    t.assertEqual(read(ART), read(MAP_ART), "CardArt BETA/map byte-identical")
    for rel, want in PROTECTED_HASHES.items():
        t.assertEqual(sha(ROOT / rel), want, rel)
    t.assertEqual(read(ROSTER), read(MAP_ROSTER), "Roster BETA/map byte-identical")
    t.assertEqual(len(list(CARD_ART_BETA.glob("*"))), 1, "no new card art")
    t.assertEqual(len(list(CARD_ART_MAP.glob("*"))), 0, "no new card art")
    t.assertIn("CardArt.edgeOf", read(ART))


def round15(t) -> None:
    t.assertTrue(REPORT.is_file())
    art = read(ART)
    t.assertEqual(art.count("TextScaled = true"), 1)
    for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
        t.assertNotIn(banned, art.lower())
    t.assertNotIn('Instance.new("UITextSizeConstraint")', art)
    for font in re.findall(r"Enum\.Font\.(\w+)", art):
        t.assertTrue(font.startswith("BuilderSans"), font)
    t.assertEqual(sha(CONTRACT), PROTECTED_HASHES["docs/CARD-ART-CONTRACT.md"])
    t.assertTrue(any(tok in art for tok in ("CardArt.edgeOf", "function CardArt.heroLetter")))


def round16(t) -> None:
    t.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS81.md must exist")
    doc = read(REPORT)
    for token in ("TEST ONLY", "0 Studio Play frames", "Target 1", "Target 2", "Target 3", "Target 4",
                  "drawn-before.json", "drawn-after.json", "before and after", "Recommendation", "MONOGRAM",
                  "CARD-FALLBACK-AUDIT.md"):
        t.assertIn(token.lower() if token == "before and after" else token, doc.lower() if token == "before and after" else doc)


def round17(t) -> None:
    for name in ("README.md", "fail-first.log", "focused.log", "card-suite.log", "proof-ledger.log",
                 "queue.log", "merge-heading.log", "drawn-before.json", "drawn-after.json", "before-after.md"):
        t.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass81/{name} must exist")
    before, after = before_after()
    t.assertEqual(before["summary"]["visible_crest"], 0)
    t.assertEqual(before["summary"]["letters_ok"], 0)
    t.assertEqual(before["summary"]["edges_ok"], 0)
    t.assertEqual(after["summary"]["visible_crest"], 43)
    t.assertEqual(after["summary"]["letters_ok"], 43)
    t.assertEqual(after["summary"]["edges_ok"], 43)
    t.assertEqual(after["summary"]["crest_exact"], 43)
    t.assertEqual(after["summary"]["text_min"] >= 4.5, True)
    t.assertTrue(read(CAPTURES / "before-after.md").strip())


def round18(t) -> None:
    ledger = read(LEDGER)
    rows = [line for line in ledger.splitlines() if line.startswith("| card audit pass 81 |")]
    t.assertGreaterEqual(len(rows), 20, len(rows))
    for line in rows:
        t.assertIn("TEST ONLY", line)
    t.assertTrue(any("| 20 |" in line for line in rows), rows[-1] if rows else "")
    t.assertTrue(any(re.search(r"\| [0-9a-f]{7,} \| TEST ONLY \|$", line) for line in rows), "artifact hash reference")


def round19(t) -> None:
    for path in (QUEUE, BUCK, CURRENT, WHERE):
        t.assertIn("Pass 81", read(path), path.name)
    board = read(BOARD)
    first = board[board.index("### ["):]
    head = first.split("\n\n")[0] + "\n\n" + (first.split("\n\n")[1] if "\n\n" in first else "")
    t.assertIn("FROM: BUCK", head)
    t.assertIn("CST", head.splitlines()[0])
    t.assertIn("pass 81", first.lower())
    t.assertIn("OWNER-DECISIONS.md", first[:1600])
    readme = read(README)
    t.assertIn("# 11358 tests, stdlib only", readme)
    prog = json.loads(read(PROGRESS))
    checks = "\n".join(str(x) for x in prog["checks"])
    t.assertIn("11358 Python tests", checks)


def round20(t) -> None:
    t.assertTrue(REPORT.is_file())
    proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "proof_ledger.py"), "--check"],
                          cwd=str(ROOT), text=True, capture_output=True, timeout=120)
    t.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
    t.assertIn("TEST ONLY", proc.stdout)
    q = subprocess.run([sys.executable, str(ROOT / "scripts" / "queue_check.py")],
                       cwd=str(ROOT), text=True, capture_output=True, timeout=120)
    t.assertEqual(q.returncode, 0, q.stdout + q.stderr)
    status = subprocess.run([sys.executable, str(ROOT / "scripts" / "test" / "card_lane_status.py")],
                            cwd=str(ROOT), text=True, capture_output=True, timeout=120)
    t.assertEqual(status.returncode, 0, status.stdout + status.stderr)
    t.assertIn("CARD LANE STATUS: OK", status.stdout)
    doc = read(REPORT)
    for token in ("proof_ledger --check", "queue_check", "HEAD:main", "11358"):
        t.assertIn(token, doc)


ROUNDS = [round01, round02, round03, round04, round05, round06, round07, round08, round09, round10,
          round11, round12, round13, round14, round15, round16, round17, round18, round19, round20]


def run_round(n: int, case) -> None:
    ROUNDS[n - 1](case)
