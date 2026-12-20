"""Pickaxe feel pass 111 round 09: BUILD covers missing mesh part fallback and once per tier recommendation (TEST ONLY)."""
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
class PickaxeFeelPass111Round09Test(unittest.TestCase):
    def test_round_09_build(self):
        linked(self)
        doc = txt(DOC)
        s = sec("BUILD")
        for needle in ("Pickaxe.build", "[Pick] <tier>", "no mesh in ReplicatedStorage.ToolMeshes.<template>", "3.30 x 0.18 x 0.18", "2.20", "once per tier per session", "8 lines total"):
            self.assertIn(needle, s)
        self.assertIn("Dedupe to once per tier per session", s)
if __name__ == "__main__":
    unittest.main()
