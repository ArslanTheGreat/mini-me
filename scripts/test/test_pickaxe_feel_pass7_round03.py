"""Pickaxe feel pass 7 round 3: strafe start push accent (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03StrafePush(unittest.TestCase):
    def test_strafe_push_state_pose_and_reset(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.STRAFE_PUSH = 0.012", c)
        self.assertIn("PickaxeCarry.STRAFE_PUSH_BLEND = 0.10", c)
        self.assertIn('character:SetAttribute("HG_PickCarryStrafePush", nil)', c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")])
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local strafePushBlend = tonumber(PickaxeCarry.STRAFE_PUSH_BLEND) or 0.10", "local strafeOn = strafeSign ~= 0",
                  "if strafeOn and st.lastStrafeOn ~= true then", "st.strafePush = 1", "st.lastStrafeOn = strafeOn"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastStrafeMag = strafeNow"), motion.index("local strafeOn = strafeSign ~= 0"))
        self.assertLess(motion.index("st.lastStrafeOn = strafeOn"), motion.index("local backAt = tonumber(PickaxeCarry.BACK_SPEED)"))
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local strafePush = if isFiniteNumber(st.strafePush) then math.clamp(st.strafePush, 0, 1) else 0",
                  "local strafePushSway = tonumber(PickaxeCarry.STRAFE_PUSH) or 0.012",
                  "side = side + strafePush * (if isFiniteNumber(st.lastStrafeSign) then st.lastStrafeSign else 0) * strafePushSway * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("local strafeFlipSway = tonumber(PickaxeCarry.STRAFE_FLIP) or 0.022"),
                        feel.index("local strafePush = if isFiniteNumber(st.strafePush)"))
        self.assertIn("strafePush = strafePush", feel[feel.index("return {"):])
        self.assertIn('character:SetAttribute("HG_PickCarryStrafePush", math.floor((feel and feel.strafePush or 0) * 100) / 100)', c)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("strafePush = 0,", "lastStrafeOn = false,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
