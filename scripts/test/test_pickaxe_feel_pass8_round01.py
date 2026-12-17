"""Pickaxe feel pass 8 round 1: sprint stop settle dip (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01RunStop(unittest.TestCase):
    def test_run_stop_state_pose_and_reset(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RUN_STOP = 0.018", c)
        self.assertIn("PickaxeCarry.RUN_STOP_BLEND = 0.12", c)
        self.assertIn('character:SetAttribute("HG_PickCarryRunStop", nil)', c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")])
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local runStopBlend = tonumber(PickaxeCarry.RUN_STOP_BLEND) or 0.12", "local runNow = runTarget",
                  "if isFiniteNumber(st.lastRunMag) and st.lastRunMag > 0.2 and runNow < 0.05 then",
                  "st.runStop = 1", "st.lastRunMag = runNow"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastRunOn = runOn"), motion.index("local runNow = runTarget"))
        self.assertLess(motion.index("st.lastRunMag = runNow"), motion.index("st.air = smoothValue"))
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local runStop = if isFiniteNumber(st.runStop) then math.clamp(st.runStop, 0, 1) else 0",
                  "local runStopDip = tonumber(PickaxeCarry.RUN_STOP) or 0.018",
                  "dip = dip + runStop * runStopDip * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("dip = dip + walkStop * walkStopDip * carryWeight"), feel.index("local runStop = if isFiniteNumber(st.runStop)"))
        self.assertIn("runStop = runStop", feel[feel.index("return {"):])
        self.assertIn('character:SetAttribute("HG_PickCarryRunStop", math.floor((feel and feel.runStop or 0) * 100) / 100)', c)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("runStop = 0,", "lastRunMag = 0,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
