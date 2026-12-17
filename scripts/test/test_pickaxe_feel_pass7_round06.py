"""Pickaxe feel pass 7 round 6: walk stop settle dip (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06WalkStop(unittest.TestCase):
    def test_walk_stop_state_pose_and_reset(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_STOP = 0.014", c)
        self.assertIn("PickaxeCarry.WALK_STOP_BLEND = 0.12", c)
        self.assertIn('character:SetAttribute("HG_PickCarryWalkStop", nil)', c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")])
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local walkStopBlend = tonumber(PickaxeCarry.WALK_STOP_BLEND) or 0.12", "local walkNow = walkTarget",
                  "if isFiniteNumber(st.lastWalkMag) and st.lastWalkMag > 0.2 and walkNow < 0.05 then",
                  "st.walkStop = 1", "st.lastWalkMag = walkNow"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastWalkOn = walkOn"), motion.index("local walkNow = walkTarget"))
        self.assertLess(motion.index("st.lastWalkMag = walkNow"), motion.index("local runOn = runTarget >= 0.15"))
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local walkStop = if isFiniteNumber(st.walkStop) then math.clamp(st.walkStop, 0, 1) else 0",
                  "local walkStopDip = tonumber(PickaxeCarry.WALK_STOP) or 0.014",
                  "dip = dip + walkStop * walkStopDip * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("dip = dip + runSettle * settleDip * carryWeight"), feel.index("local walkStop = if isFiniteNumber(st.walkStop)"))
        self.assertIn("walkStop = walkStop", feel[feel.index("return {"):])
        self.assertIn('character:SetAttribute("HG_PickCarryWalkStop", math.floor((feel and feel.walkStop or 0) * 100) / 100)', c)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("walkStop = 0,", "lastWalkMag = 0,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
