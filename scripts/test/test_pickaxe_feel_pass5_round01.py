"""Pickaxe feel pass 5 round 1: motion state changes dip the carry briefly (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01ShiftDip(unittest.TestCase):
    def test_motion_shift_dip(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.SHIFT_DIP = 0.018", "PickaxeCarry.SHIFT_BLEND = 0.09"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local shiftRaw = math.clamp(math.abs(walkTarget - (st.lastWalkTarget or walkTarget)) + math.abs(runTarget - (st.lastRunTarget or runTarget)), 0, 1)",
                  "st.lastWalkTarget = walkTarget", "st.lastRunTarget = runTarget",
                  "local shiftBlend = tonumber(PickaxeCarry.SHIFT_BLEND) or 0.09",
                  "st.shift = math.max(shiftRaw, smoothValue(st.shift, 0, stepClamped, shiftBlend))"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local shift = if isFiniteNumber(st.shift) then math.clamp(st.shift, 0, 1) else 0",
                  "local shiftDip = tonumber(PickaxeCarry.SHIFT_DIP) or 0.018",
                  "dip = dip + shift * shiftDip * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryShift", math.floor((feel and feel.shift or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryShift", nil)', c)
        self.assertIn("shift = 0,", c)
        self.assertIn("lastWalkTarget = nil,", c)
        self.assertIn("lastRunTarget = nil,", c)
if __name__ == "__main__":
    unittest.main()
