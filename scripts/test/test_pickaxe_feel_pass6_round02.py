"""Pickaxe feel pass 6 round 2: starting a walk dips the carry once (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02WalkPush(unittest.TestCase):
    def test_walk_start_push_dip(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.WALK_PUSH = 0.020", "PickaxeCarry.WALK_PUSH_BLEND = 0.10"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local walkPushBlend = tonumber(PickaxeCarry.WALK_PUSH_BLEND) or 0.10",
                  "local walkOn = walkTarget >= 0.15",
                  "if walkOn and st.lastWalkOn ~= true then",
                  "st.walkPush = 1",
                  "st.walkPush = smoothValue(st.walkPush, 0, stepClamped, walkPushBlend)",
                  "st.lastWalkOn = walkOn"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local walkPush = if isFiniteNumber(st.walkPush) then math.clamp(st.walkPush, 0, 1) else 0",
                  "local walkPushLift = tonumber(PickaxeCarry.WALK_PUSH) or 0.020",
                  "lift = lift - walkPush * walkPushLift * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryWalkPush", math.floor((feel and feel.walkPush or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryWalkPush", nil)', c)
        self.assertIn("walkPush = 0,", c)
        self.assertIn("lastWalkOn = false,", c)
if __name__ == "__main__":
    unittest.main()
