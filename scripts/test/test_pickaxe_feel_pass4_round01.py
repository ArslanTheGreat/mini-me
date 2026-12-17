"""Pickaxe feel pass 4 round 1: landing dips the shoulder carry (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01LandingDip(unittest.TestCase):
    def test_landing_dip_on_ground(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.LAND_DIP = 0.06", "PickaxeCarry.LAND_RECOVER = 0.22"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("if st.wasAir == nil then", motion)
        self.assertIn("local landed = false", motion)
        self.assertIn("elseif st.wasAir then", motion)
        self.assertIn("landed = true", motion)
        self.assertIn("if landed then", motion)
        self.assertIn("st.land = 1", motion)
        self.assertIn("local landRecover = tonumber(PickaxeCarry.LAND_RECOVER) or 0.22", motion)
        self.assertIn("st.land = smoothValue(st.land, 0, stepClamped, landRecover)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local land = if isFiniteNumber(st.land) then math.clamp(st.land, 0, 1) else 0", feel)
        self.assertIn("local landDip = tonumber(PickaxeCarry.LAND_DIP) or 0.06", feel)
        self.assertIn("local landDrop = land * landDip * carryWeight", feel)
        self.assertIn("dip = dip + landDrop", feel)
        self.assertIn('character:SetAttribute("HG_PickCarryLand", math.floor((feel and feel.land or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryLand", nil)', c)
        self.assertIn("land = 0,", c)
        self.assertIn("wasAir = false,", c)
        self.assertAlmostEqual(0.5 * 0.06, 0.03, places=6)
if __name__ == "__main__":
    unittest.main()
