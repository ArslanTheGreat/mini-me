"""Pickaxe feel pass 84 round 15: ore bar runs a touch longer than seam and the break bar reads strongest (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round15Test(unittest.TestCase):
    def test_round_15_ore_bar(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("local BREAK_BAR_WIDTH_GAIN = 1.12", c)
        self.assertIn("local ORE_BAR_WIDTH_GAIN = 1.06", c)
        self.assertLess(f.index("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN"), f.index("barWidth = barWidth * ORE_BAR_WIDTH_GAIN"))
        self.assertLess(f.index("barWidth = barWidth * ORE_BAR_WIDTH_GAIN"), f.index("if onPhone then\n\t\t\tbarWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)"))
        self.assertIn("oreImpactBarHold, 1.12", f)
        def width(breaking, ore, base=0.72 * 1.15):
            if breaking:
                base *= 1.12
            if ore:
                base *= 1.06
            return base
        seam = width(False, False)
        ore = width(False, True)
        brk = width(True, False)
        self.assertGreater(ore, seam)
        self.assertGreater(brk, ore)
        self.assertLess(ore / seam, 1.12)
        self.assertIn("oreBarHold", f)
        self.assertIn("barSeconds = barSeconds * oreBarHold", f)
        parity(self)
if __name__ == "__main__":
    unittest.main()
