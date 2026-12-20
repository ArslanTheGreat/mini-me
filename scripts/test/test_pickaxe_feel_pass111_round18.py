"""Pickaxe feel pass 111 round 18: extras: SAVE, TALK, AWARD and SHAPE sections cover open card-lane and shape items (TEST ONLY)."""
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
    m = re.search(r"^## \d+\. " + re.escape(label) + r" - .*?$", doc, re.M)
    if not m:
        return ""
    rest = doc[m.end():]
    n = re.search(r"^## \d+\. ", rest, re.M)
    return rest[:n.start()] if n else rest
def sections():
    doc = txt(DOC)
    parts = re.split(r"(?m)^## (?=\d+\. )", doc)
    return [p for p in parts[1:] if re.match(r"\d+\. ", p)]
def linked(t):
    t.assertTrue(DOC.exists(), "decision pack missing")
    t.assertIn("OWNER-DECISIONS.md", txt(BUCK), "BUCK-HANDOFF link missing")
    t.assertIn("OWNER-DECISIONS.md", txt(CURRENT), "CURRENT-STATE link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    t.assertIn("OWNER-DECISIONS.md", first.split("\n\n")[1] if "\n\n" in first else first, "board heading does not point at pack")
class PickaxeFeelPass111Round18Test(unittest.TestCase):
    def test_round_18_extras(self):
        linked(self)
        doc = txt(DOC)
        save = sec("SAVE"); talk = sec("TALK"); award = sec("AWARD"); shape = sec("SHAPE")
        for needle in ("Save.hydrate", "non-table", "cards", "GirlCards.saved", "empty table", "Fix Save.hydrate"):
            self.assertIn(needle, save)
        for needle in ("HG_TalkOpen", "no writer", "GirlCompanions", "HG_TalkOpen` true", "false on talk close", "Add the writer"):
            self.assertIn(needle, talk)
        for needle in ("25 Shards", "3", "0 on repeat", "Glimmer", "EXP", "once per girl", "Keep 25 Shards + 3 EXP once, zero on repeat"):
            self.assertIn(needle, award)
        for needle in ("starter", "steel", "titanium", "obsidian", "void", "rbxassetid://135832411190704", "0.857 x 0.074 x 0.578", "A now", "C only", "PickaxeLadder"):
            self.assertIn(needle, shape)
if __name__ == "__main__":
    unittest.main()
