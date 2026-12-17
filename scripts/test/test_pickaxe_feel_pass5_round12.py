"""Pickaxe feel pass 5 round 12: swings lift the carry a touch by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12SwingLift(unittest.TestCase):
    def test_swing_lift_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.STAGE_LIFT = { 0, -0.006, 0.010 }", c)
        self.assertIn("PickaxeCarry.SWING_LIFT_BLEND = 0.08", c)
        fn = c[c.index("function PickaxeCarry.swingLiftFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.STAGE_LIFT[n]", fn)
        self.assertIn("return math.clamp(value, -0.02, 0.02)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local liftTarget = if target == 0 then PickaxeCarry.swingLiftFor(rawStage) else 0", step)
        self.assertIn("local liftBlend = tonumber(PickaxeCarry.SWING_LIFT_BLEND) or 0.08", step)
        self.assertIn("st.swingLift = smoothValue(st.swingLift, liftTarget, stepClamped, liftBlend)", step)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local swingLift = if isFiniteNumber(st.swingLift) then math.clamp(st.swingLift, -0.02, 0.02) else 0", feel)
        self.assertIn("lift = lift + swingLift * carryWeight", feel)
        self.assertIn('character:SetAttribute("HG_PickCarrySwingLift", math.floor((feel and feel.swingLift or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarrySwingLift", nil)', c)
        self.assertIn("swingLift = 0,", c)
if __name__ == "__main__":
    unittest.main()
