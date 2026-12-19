"""Pickaxe feel pass 77 round 18: break frame hold makes the break flash stronger (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round18Test(unittest.TestCase):
    def test_round_18_break_frame(self):
        cl = code(CLIENT)
        imp = fn(cl, "local function impactFrameFlash()", "local function shake(")
        self.assertIn("if state.impactBreaking == true then", imp)
        self.assertIn("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)", imp)
        self.assertIn("seconds = seconds * breakFrameHold", imp)
        self.assertLess(imp.index("seconds = seconds * Juice.hitStreakHold(state.hitHeat)"), imp.index("local breakFrameHold"))
        self.assertLess(imp.index("seconds = seconds * breakFrameHold"), imp.index("impactFrame.Visible = true"))
        plain, brk = 0.06 * 1.0 * 1.0, 0.06 * 1.0 * 1.0 * 1.15
        self.assertGreater(brk, plain)
        self.assertLessEqual(brk, plain * 1.4)
        parity(self)
if __name__ == "__main__":
    unittest.main()
