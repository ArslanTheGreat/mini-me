"""Pickaxe feel pass 3 round 6: air cuts strafe lean and step sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06AirCut(unittest.TestCase):
    def test_air_cut(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_STRAFE_CUT = 0.35", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local airCut = tonumber(PickaxeCarry.AIR_STRAFE_CUT) or 0.35", feel)
        self.assertIn("side = side * (1 - air * airCut)", feel)
        self.assertIn("bend = bend * (1 - air * airCut)", feel)
        self.assertIn("lift = lift - math.abs(strafeWave) * strafeBob * carryWeight * air * airCut", feel)
        self.assertAlmostEqual(1 - 1 * 0.35, 0.65, places=6)
if __name__ == "__main__":
    unittest.main()
