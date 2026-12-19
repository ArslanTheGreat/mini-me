"""Pickaxe feel pass 84 round 14: break bar reads stronger than a plain hit (TEST ONLY)."""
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
class PickaxeFeelPass84Round14Test(unittest.TestCase):
    def test_round_14_break_bar(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("if state.impactBreaking == true then", f)
        self.assertIn("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN", f)
        self.assertIn("barHeight = barHeight * BREAK_BAR_WIDTH_GAIN", f)
        self.assertLess(f.index("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN"), f.index("if onPhone then\n\t\t\tbarWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)"))
        self.assertIn("if state.impactOreHit == true then\n\t\t\tbarWidth = barWidth * ORE_BAR_WIDTH_GAIN", f)
        def bar(breaking, width=0.72 * 1.15, height=0.012 * 1.15, phone=True, scale=1.0):
            if breaking:
                width *= 1.12
                height *= 1.12
            if phone:
                width = min(width, 0.62)
                height = max(height, 0.012)
            return width, height
        plain_w, plain_h = bar(False)
        break_w, break_h = bar(True, 0.72 * 1.15, 0.012 * 1.15, phone=False, scale=1.0)
        plain_des_w, plain_des_h = bar(False, 0.72 * 1.15, 0.012 * 1.15, phone=False)
        self.assertGreater(break_w, plain_des_w)
        self.assertGreater(break_h, plain_des_h)
        self.assertLessEqual(bar(True)[0], 0.62)
        parity(self)
if __name__ == "__main__":
    unittest.main()
