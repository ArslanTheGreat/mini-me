"""Pickaxe feel pass 8 round 8: landing strafe side sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08LandingStrafeSway(unittest.TestCase):
    def test_landing_strafe_side_sway(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_STRAFE_SWAY = 0.012", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local landStrafeSway = tonumber(PickaxeCarry.LAND_STRAFE_SWAY) or 0.012",
                  "side = side + land * strafe * landStrafeSway * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headLift = headLift - land * landHead * carryWeight"),
                        feel.index("local landStrafeSway = tonumber(PickaxeCarry.LAND_STRAFE_SWAY)"))
        self.assertLess(feel.index("side = side + land * strafe * landStrafeSway * carryWeight"),
                        feel.index("local accelOut = accel"))
if __name__ == "__main__":
    unittest.main()
