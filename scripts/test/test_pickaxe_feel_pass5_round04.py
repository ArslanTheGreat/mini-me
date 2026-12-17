"""Pickaxe feel pass 5 round 4: harder falls deepen the landing dip (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04FallLanding(unittest.TestCase):
    def test_fall_speed_scales_landing(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.LAND_FALL_MAX = 22", "PickaxeCarry.LAND_FALL_BOOST = 0.35"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("if airborne and isFiniteNumber(rise) and rise < 0 then",
                  "if not isFiniteNumber(st.fallSpeed) or fall > st.fallSpeed then",
                  "st.fallSpeed = fall",
                  "local fallMax = tonumber(PickaxeCarry.LAND_FALL_MAX) or 22",
                  "local fallBoost = tonumber(PickaxeCarry.LAND_FALL_BOOST) or 0.35",
                  "st.landBoost = math.clamp(1 + (fall / fallMax) * fallBoost, 1, 1 + fallBoost)",
                  "st.fallSpeed = 0"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local landBoost = if isFiniteNumber(st.landBoost) then math.clamp(st.landBoost, 1, 1.35) else 1",
                  "local landDrop = land * landDip * carryWeight * landBoost * landMove"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryLandBoost", math.floor((feel and feel.landBoost or 1) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryLandBoost", nil)', c)
        self.assertIn("fallSpeed = 0,", c)
        self.assertIn("landBoost = 1,", c)
if __name__ == "__main__":
    unittest.main()
