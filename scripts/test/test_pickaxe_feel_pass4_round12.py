"""Pickaxe feel pass 4 round 12: later swings drop the shoulder carry a little (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12SwingDrop(unittest.TestCase):
    def test_swing_drop_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SWING_DROP = { 0, 0.012, 0.022 }", c)
        self.assertIn("PickaxeCarry.DROP_BLEND = 0.10", c)
        fn = c[c.index("function PickaxeCarry.swingDropFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.SWING_DROP[n]", fn)
        self.assertIn("return math.clamp(value, 0, 0.05)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local dropTarget = if target == 0 then PickaxeCarry.swingDropFor(rawStage) else 0", step)
        self.assertIn("local dropBlend = tonumber(PickaxeCarry.DROP_BLEND) or 0.10", step)
        self.assertIn("st.drop = smoothValue(st.drop, dropTarget, step, dropBlend)", step)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local swingDrop = if isFiniteNumber(st.drop) then math.clamp(st.drop, 0, 0.05) else 0", feel)
        self.assertIn("lift = lift - swingDrop * carryWeight", feel)
        self.assertIn('character:SetAttribute("HG_PickCarryDrop", math.floor((feel and feel.drop or 0) * 100) / 100)', c)
        self.assertIn("drop = 0,", c)
if __name__ == "__main__":
    unittest.main()
