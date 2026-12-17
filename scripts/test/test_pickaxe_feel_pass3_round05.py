"""Pickaxe feel pass 3 round 5: strafe steps add side sway and bob (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05StrafeStep(unittest.TestCase):
    def test_strafe_step_wave(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.STRAFE_SWAY = 0.024", "PickaxeCarry.STRAFE_RATE = 11.5", "PickaxeCarry.STRAFE_BOB = 0.018"):
            self.assertIn(s, c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local strafeWave = math.sin(t * strafeRate) * math.abs(strafe)", feel)
        self.assertIn("side = side + strafeWave * strafeSway * carryWeight", feel)
        self.assertIn("lift = lift + math.abs(strafeWave) * strafeBob * carryWeight", feel)
        self.assertAlmostEqual(math.sin(0) * 0.024, 0.0, places=6)
        self.assertLessEqual(abs(math.sin(123.0 * 11.5) * 0.024), 0.024)
if __name__ == "__main__":
    unittest.main()
