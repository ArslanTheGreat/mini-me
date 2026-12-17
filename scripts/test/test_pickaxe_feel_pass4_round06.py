"""Pickaxe feel pass 4 round 6: landing holds the dip for a short beat (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06LandingHold(unittest.TestCase):
    def test_landing_hold_before_recovery(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_HOLD = 0.06", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local landHold = tonumber(PickaxeCarry.LAND_HOLD) or 0.06", motion)
        self.assertIn("st.landHold = (if isFiniteNumber(st.landHold) then st.landHold else 0) + stepClamped", motion)
        self.assertIn("if st.landHold >= landHold then", motion)
        self.assertIn("st.landHold = 0", motion)
        self.assertIn("st.land = smoothValue(st.land, 0, stepClamped, landRecover)", motion)
        self.assertLess(motion.index("if st.landHold >= landHold then"), motion.index("st.land = smoothValue(st.land, 0, stepClamped, landRecover)"))
        self.assertIn("landHold = 0,", c)
if __name__ == "__main__":
    unittest.main()
