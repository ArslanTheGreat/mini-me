"""Pickaxe feel pass 5 round 11: swings lean the carry by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11SwingLean(unittest.TestCase):
    def test_swing_lean_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.STAGE_LEAN = { 0, -0.012, 0.012 }", c)
        self.assertIn("PickaxeCarry.LEAN_BLEND = 0.09", c)
        fn = c[c.index("function PickaxeCarry.swingLeanFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.STAGE_LEAN[n]", fn)
        self.assertIn("return math.clamp(value, -0.03, 0.03)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local leanTarget = if target == 0 then PickaxeCarry.swingLeanFor(rawStage) else 0", step)
        self.assertIn("local leanBlend = tonumber(PickaxeCarry.LEAN_BLEND) or 0.09", step)
        self.assertIn("st.swingLean = smoothValue(st.swingLean, leanTarget, stepClamped, leanBlend)", step)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local swingLean = if isFiniteNumber(st.swingLean) then math.clamp(st.swingLean, -0.03, 0.03) else 0", feel)
        self.assertIn("side = side + swingLean * carryWeight", feel)
        self.assertIn('character:SetAttribute("HG_PickCarryLean", math.floor((feel and feel.lean or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryLean", nil)', c)
        self.assertIn("swingLean = 0,", c)
if __name__ == "__main__":
    unittest.main()
