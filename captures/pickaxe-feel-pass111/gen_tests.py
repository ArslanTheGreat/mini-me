"""Pass 111 generator: 20 fail-first owner decision pack checks (TEST ONLY docs task)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 111 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
DOC = ROOT / "docs/OWNER-DECISIONS.md"
BUCK = ROOT / "docs/BUCK-HANDOFF.md"
CURRENT = ROOT / "docs/CURRENT-STATE.md"
BOARD = ROOT / "BOARD-BUFFY.md"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
SAVE = BETA / "server/Save.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
GEMKIN_M = BETA / "shared/GemkinMining.luau"
GEMKIN_P = BETA / "shared/GemkinPools.luau"
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def sec(label: str) -> str:
    doc = txt(DOC)
    m = re.search(r"^## \\d+\\. " + re.escape(label) + r" - .*?$", doc, re.M)
    if not m:
        return ""
    rest = doc[m.end():]
    n = re.search(r"^## \\d+\\. ", rest, re.M)
    return rest[:n.start()] if n else rest
def sections():
    doc = txt(DOC)
    parts = re.split(r"(?m)^## (?=\\d+\\. )", doc)
    return [p for p in parts[1:] if re.match(r"\\d+\\. ", p)]
def linked(t):
    t.assertTrue(DOC.exists(), "decision pack missing")
    t.assertIn("OWNER-DECISIONS.md", txt(BUCK), "BUCK-HANDOFF link missing")
    t.assertIn("OWNER-DECISIONS.md", txt(CURRENT), "CURRENT-STATE link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    t.assertIn("OWNER-DECISIONS.md", first.split("\\n\\n")[1] if "\\n\\n" in first else first, "board heading does not point at pack")
class PickaxeFeelPass111Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        linked(self)
        doc = txt(DOC)
{body}
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("decision pack exists and opens with a one screen summary of 16 decisions", "summary_count", '''        self.assertIn("## One screen summary", doc)
        self.assertIn("Total decisions: **16**", doc)
        self.assertLess(doc.index("## One screen summary"), doc.index("## 1. CURVE"))
        self.assertEqual(len(sections()), 16)'''),
("summary lists 12 plain fault fixes, 4 taste choices, 12 block now and 4 can wait labels", "summary_split", '''        s = doc[doc.index("## One screen summary"):doc.index("## 1. CURVE")]
        self.assertIn("Plain fault fixes: **12**", s)
        self.assertIn("Taste choices: **4**", s)
        self.assertIn("**Block work now (12):** CURVE, GRIP, PRINTS, BUILD, MINE-HIT, MINE-DRAG, MINE-RESET, SYNC, TOAST, SAVE, TALK, GEMKIN", s)
        self.assertIn("**Can wait (4):** ART, SPACING, AWARD, SHAPE", s)'''),
("every decision has one short label and a fast-path answer line for all 16 labels", "labels", '''        labels = re.findall(r"^## \\d+\\. ([A-Z-]+) - ", doc, re.M)
        self.assertEqual(labels, ["CURVE", "GRIP", "PRINTS", "BUILD", "MINE-HIT", "MINE-DRAG", "MINE-RESET", "SYNC", "ART", "SPACING", "TOAST", "GEMKIN", "SAVE", "TALK", "AWARD", "SHAPE"])
        self.assertEqual(len(set(labels)), 16)
        fast = doc[doc.index("Fast path"):doc.index("- This pass changes")]
        for lab in labels:
            self.assertIn(lab, fast)
        self.assertIn("Answer with the short label", doc)'''),
("each decision section gives question, options, real numbers, do nothing result and one recommendation", "section_fields", '''        for part in sections():
            for field in ("**Question:**", "**Options:**", "**Real numbers:**", "**If we do nothing:**", "**Recommendation:**"):
                self.assertIn(field, part, part.splitlines()[0])
        self.assertGreaterEqual(doc.count("**Recommendation:**"), 16)'''),
("every decision is marked taste or plain fault fix and block now or can wait in its heading", "classification", '''        marks = re.findall(r"^## \\d+\\. ([A-Z-]+) - .*?\\((Taste|Plain fault fix), (block now|can wait)\\)", doc, re.M)
        self.assertEqual(len(marks), 16)
        taste = [lab for lab, typ, _ in marks if typ == "Taste"]
        faults = [lab for lab, typ, _ in marks if typ == "Plain fault fix"]
        block = [lab for lab, _, when in marks if when == "block now"]
        wait = [lab for lab, _, when in marks if when == "can wait"]
        self.assertEqual(taste, ["CURVE", "SPACING", "AWARD", "SHAPE"])
        self.assertEqual(faults, ["GRIP", "PRINTS", "BUILD", "MINE-HIT", "MINE-DRAG", "MINE-RESET", "SYNC", "ART", "TOAST", "GEMKIN", "SAVE", "TALK"])
        self.assertEqual(block, ["CURVE", "GRIP", "PRINTS", "BUILD", "MINE-HIT", "MINE-DRAG", "MINE-RESET", "SYNC", "TOAST", "GEMKIN", "SAVE", "TALK"])
        self.assertEqual(wait, ["ART", "SPACING", "AWARD", "SHAPE"])'''),
("CURVE gives the real tier numbers, options A B C, do-nothing effect and recommendation B", "curve", '''        s = sec("CURVE")
        for needle in ("0.900", "0.703", "1.406", "2.109", "0.00910", "0.6667", "0.70", "9372", "9679", "-55.37%", "-79.84%", "9720", "1.400", "0.006", "2.29x-2.60x", "1.03x-1.04x", "A = speed only", "B = price only", "C = both", "**B**"):
            self.assertIn(needle, s)
        self.assertIn("No ladder", doc)'''),
("GRIP gives size.X error and correct longest-axis hold for all eight tiers", "grip", '''        s = sec("GRIP")
        for needle in ("Pickaxe.luau", "3.30000", "size.X", "0.09630", "0.09928", "1.26489", "0.3833", "0.38511", "11.67%", "1.16561", "1.16859", "0.02932", "0.03023", "all eight tiers"):
            self.assertIn(needle, s)
        self.assertIn("Fix it", s)'''),
("PRINTS covers protected Mining and Swing per-swing prints and recommends quiet by default", "prints", '''        s = sec("PRINTS")
        for needle in ("[Mining]", "[Swing]", "PhysicalMining", "MineLifeClient", "every landed swing", "click ignored", "genuine warning and error"):
            self.assertIn(needle, s)
        self.assertIn("Quiet by default", s)'''),
("BUILD covers missing mesh part fallback and once per tier recommendation", "build", '''        s = sec("BUILD")
        for needle in ("Pickaxe.build", "[Pick] <tier>", "no mesh in ReplicatedStorage.ToolMeshes.<template>", "3.30 x 0.18 x 0.18", "2.20", "once per tier per session", "8 lines total"):
            self.assertIn(needle, s)
        self.assertIn("Dedupe to once per tier per session", s)'''),
("MINE-HIT covers mouse press repeat with beginPress, startPatternLoop and one click one swing", "mine_hit", '''        s = sec("MINE-HIT")
        for needle in ("one hit per click", "beginPress(input, false)", "startPatternLoop()", "machine-gun", "One click, one swing"):
            self.assertIn(needle, s)
        self.assertIn("MineLifeClient", s)'''),
("MINE-DRAG covers touch-only drag cancel and recommends mouse plus touch 18 px slop", "mine_drag", '''        s = sec("MINE-DRAG")
        for needle in ("finishPress", "TOUCH_TAP_SLOP", "18 px", "press.touch", "mouse drag never cancels", "Fix it"):
            self.assertIn(needle, s)'''),
("MINE-RESET covers missing reset listener and recommends patternReset plus publishPattern idle", "mine_reset", '''        s = sec("MINE-RESET")
        for needle in ("HG_PickSwingReset", "patternReset", "publishPattern(0, \\"idle\\", false)", "Tool.Equipped", "1.0 s pause", "left or right", "Add the listener"):
            self.assertIn(needle, s)'''),
("SYNC covers 37 differing copies, 17 origin and 20 older, three commits and pin refresh", "sync", '''        s = sec("SYNC")
        for needle in ("37", "17", "20", "cd93ddcee", "8f0f137a2", "439ef1ae3", "RENDER_PRIORITY", "+10", "+16", "glimmer", "exp", "qualityShardRate", "corePay", "Sync"):
            self.assertIn(needle, s)'''),
("ART covers 43 missing jpgs, contract size and format, checker and drawn fallback", "art", '''        s = sec("ART")
        for needle in ("43", "assets/card-art/<id>.jpg", "JPEG", "132 x 200", "33:50", "0.66", "512 KB", "CARD-ART-CONTRACT.md", "python3 scripts/test/card_art_check.py <folder>", "CARD ART CHECK: OK - 43/43 files ready", "drawn fallback"):
            self.assertIn(needle, s)'''),
("SPACING covers 28 studs, 29 non-mine spots, 59 and 35 pairs, 94 moves and wait recommendation", "spacing", '''        s = sec("SPACING")
        for needle in ("28 studs", "29 non-mine", "59 pairs", "35 more pairs", "94 pair moves", "anwe and coby", "5.00 studs", "1.5-stud", "**Wait.**"):
            self.assertIn(needle, s)'''),
("TOAST covers HUD 16 against server 14 and recommends keeping server 14 and aligning HUD", "toast", '''        s = sec("TOAST")
        for needle in ("16 studs", "14 studs", "MEET_RADIUS", "FIND_RADIUS", "2-stud", "server 14 is right", "Keep server 14 and change the HUD toast to 14", "Boofy"):
            self.assertIn(needle, s)'''),
("GEMKIN covers eight girls, seven plus three extra ore ids, obtainable spots and clean recommendation", "gemkin", '''        s = sec("GEMKIN")
        for needle in ("brannoc", "corin", "ines", "odile", "orla", "rook", "sable", "tamsin", "halo", "isolde", "nellmoon", "oren", "roselle", "sakura", "vireo", "nessagill", "orieltallow", "tamwick", "Great Tree route", "mine mouth cave", "deep mine zone", "one Gemkin data pass"):
            self.assertIn(needle, s)'''),
("extras: SAVE, TALK, AWARD and SHAPE sections cover open card-lane and shape items", "extras", '''        save = sec("SAVE"); talk = sec("TALK"); award = sec("AWARD"); shape = sec("SHAPE")
        for needle in ("Save.hydrate", "non-table", "cards", "GirlCards.saved", "empty table", "Fix Save.hydrate"):
            self.assertIn(needle, save)
        for needle in ("HG_TalkOpen", "no writer", "GirlCompanions", "HG_TalkOpen` true", "false on talk close", "Add the writer"):
            self.assertIn(needle, talk)
        for needle in ("25 Shards", "3", "0 on repeat", "Glimmer", "EXP", "once per girl", "Keep 25 Shards + 3 EXP once, zero on repeat"):
            self.assertIn(needle, award)
        for needle in ("starter", "steel", "titanium", "obsidian", "void", "rbxassetid://135832411190704", "0.857 x 0.074 x 0.578", "A now", "C only", "PickaxeLadder"):
            self.assertIn(needle, shape)'''),
("pack is linked from BUCK-HANDOFF and CURRENT-STATE and one short board heading points at it", "links", '''        b = txt(BUCK); c = txt(CURRENT)
        self.assertIn("OWNER-DECISIONS.md", b)
        self.assertIn("OWNER-DECISIONS.md", c)
        top = txt(BOARD)
        first = top[top.index("### ["):]
        block = first.split("\\n\\n")[1]
        self.assertIn("OWNER-DECISIONS.md", block)
        self.assertIn("FROM: BUCK", first.splitlines()[0])
        self.assertIn("CST", first.splitlines()[0])'''),
("docs task guards: no player source, protected file, ladder, card art or Gemkin data changed", "guards", '''        self.assertIn("This pass changes no player source, no protected file, no ladder, no card art and no Gemkin data", doc)
        self.assertIn("TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish", doc)
        self.assertIn("Boofy HUD files untouched", doc)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (CARRY, CLIENT, JUICE, PICKAXE, MINELIFE, SAVE, PHYSICAL, LADDER, GEMKIN_M, GEMKIN_P):
            self.assertNotIn("FEEL_PASS_111", txt(path))
        self.assertIn('price = 0, exp = 0, speed = 1.00, gap = 0.900', txt(LADDER))
        self.assertIn('price = 48000, exp = 3000, speed = 1.28, gap = 0.703', txt(LADDER))'''),
]
assert len(tests) == 20
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass111_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests")
