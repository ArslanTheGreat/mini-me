"""Pickaxe feel pass 112 round 16: pack is linked from OWNER-DECISIONS, BUCK-HANDOFF and CURRENT-STATE and board points at it (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
DOC = ROOT / "docs/STUDIO-PLAY-PACK.md"
OWNER = ROOT / "docs/OWNER-DECISIONS.md"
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
def parts():
    d = txt(DOC)
    steps = re.findall(r"^- \[ \] \*\*Step (\d+)\*\* (.+?) \*\*Expected:\*\* (.+)$", d, re.M)
    return d, steps
def section(d, start, end):
    return d[d.index(start):d.index(end)]
def linked(t):
    t.assertTrue(DOC.exists(), "Studio Play pack missing")
    for path, name in ((OWNER, "OWNER-DECISIONS"), (BUCK, "BUCK-HANDOFF"), (CURRENT, "CURRENT-STATE")):
        t.assertIn("STUDIO-PLAY-PACK.md", txt(path), name + " link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    block = first.split("\n\n")[1]
    t.assertIn("STUDIO-PLAY-PACK.md", block, "board heading does not point at pack")
    t.assertIn("FROM: BUCK", first.splitlines()[0])
    t.assertIn("CST", first.splitlines()[0])
class PickaxeFeelPass112Round16Test(unittest.TestCase):
    def test_round_16_links(self):
        linked(self)
        d, steps = parts()
        for path, name in ((OWNER, "OWNER-DECISIONS.md"), (BUCK, "BUCK-HANDOFF.md"), (CURRENT, "CURRENT-STATE.md")):
            self.assertIn("STUDIO-PLAY-PACK.md", txt(path), name)
        top = txt(BOARD)
        first = top[top.index("### ["):]
        self.assertIn("FROM: BUCK", first.splitlines()[0])
        self.assertIn("CST", first.splitlines()[0])
        self.assertIn("STUDIO-PLAY-PACK.md", first.split("\n\n")[1])
if __name__ == "__main__":
    unittest.main()
