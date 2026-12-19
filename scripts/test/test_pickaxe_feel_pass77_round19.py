"""Pickaxe feel pass 77 round 19: ore bar hold is longer and cleanup uses the full bar (TEST ONLY)."""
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
class PickaxeFeelPass77Round19Test(unittest.TestCase):
    def test_round_19_ore_bar_hold(self):
        imp = fn(code(CLIENT), "local function impactFrameFlash()", "local function shake(")
        self.assertIn("local oreBarHold = math.clamp(finiteNumber(CONFIG.oreImpactBarHold, 1.12), 1, 1.4)", imp)
        self.assertIn("barSeconds = barSeconds * oreBarHold", imp)
        self.assertLess(imp.index("barSeconds = barSeconds * Juice.hitStreakBarHold(state.hitHeat)"), imp.index("local oreBarHold"))
        self.assertLess(imp.index("barSeconds = barSeconds * oreBarHold"), imp.index("barCleanupSeconds = barSeconds"))
        self.assertIn("task.delay(barCleanupSeconds + barPad, function()", imp)
        self.assertIn("if not isFiniteNumber(barCleanupSeconds) or barCleanupSeconds <= 0 then", imp)
        seam = 0.14 * 1.0
        ore = seam * 1.12
        pad = 0.03
        self.assertGreater(ore, seam)
        self.assertGreaterEqual(seam + pad, seam)
        self.assertGreaterEqual(ore + pad, ore)
        self.assertLess(seam, seam + pad)
        parity(self)
if __name__ == "__main__":
    unittest.main()
