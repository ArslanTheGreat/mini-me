"""Pickaxe feel pass 7 round 1: sprint start push dip (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01RunPush(unittest.TestCase):
    def test_run_push_state_pose_and_reset(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RUN_PUSH = 0.022", c)
        self.assertIn("PickaxeCarry.RUN_PUSH_BLEND = 0.09", c)
        self.assertIn('character:SetAttribute("HG_PickCarryRunPush", nil)', c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")])
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local runPushBlend = tonumber(PickaxeCarry.RUN_PUSH_BLEND) or 0.09", "local runOn = runTarget >= 0.15",
                  "if runOn and st.lastRunOn ~= true then", "st.runPush = 1", "st.lastRunOn = runOn"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastWalkOn = walkOn"), motion.index("local runOn = runTarget >= 0.15"))
        self.assertLess(motion.index("st.lastRunOn = runOn"), motion.index("st.air = smoothValue"))
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local runPush = if isFiniteNumber(st.runPush) then math.clamp(st.runPush, 0, 1) else 0",
                  "local runPushLift = tonumber(PickaxeCarry.RUN_PUSH) or 0.022",
                  "lift = lift - runPush * runPushLift * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - walkPush * walkPushLift * carryWeight"), feel.index("local runPush = if isFiniteNumber(st.runPush)"),
                        "run push must come after walk push")
        ret = feel[feel.index("return {"):]
        self.assertIn("runPush = runPush", ret)
        self.assertIn('character:SetAttribute("HG_PickCarryRunPush", math.floor((feel and feel.runPush or 0) * 100) / 100)', c)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("runPush = 0,", "lastRunOn = false,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
