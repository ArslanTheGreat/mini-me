"""Pickaxe feel pass 7 round 4: turn start bank accent (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04TurnStart(unittest.TestCase):
    def test_turn_start_state_pose_and_reset(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.TURN_START = 0.014", c)
        self.assertIn("PickaxeCarry.TURN_START_BLEND = 0.09", c)
        self.assertIn('character:SetAttribute("HG_PickCarryTurnStart", nil)', c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")])
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local turnStartBlend = tonumber(PickaxeCarry.TURN_START_BLEND) or 0.09", "local turnOn = math.abs(turnTarget) > 0.05",
                  "if turnOn and st.lastTurnOn ~= true then", "st.turnStart = 1", "st.lastTurnOn = turnOn"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastTurnSign = if math.abs(turnTarget) > 0.05"), motion.index("local turnOn = math.abs(turnTarget) > 0.05"))
        self.assertLess(motion.index("st.lastTurnOn = turnOn"), motion.index("local pivotAt = tonumber(PickaxeCarry.PIVOT_AT)"))
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local turnStart = if isFiniteNumber(st.turnStart) then math.clamp(st.turnStart, 0, 1) else 0",
                  "local turnStartSway = tonumber(PickaxeCarry.TURN_START) or 0.014",
                  "side = side + turnStart * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnStartSway * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnExitSway * carryWeight"),
                        feel.index("local turnStart = if isFiniteNumber(st.turnStart)"))
        self.assertIn("turnStart = turnStart", feel[feel.index("return {"):])
        self.assertIn('character:SetAttribute("HG_PickCarryTurnStart", math.floor((feel and feel.turnStart or 0) * 100) / 100)', c)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("turnStart = 0,", "lastTurnOn = false,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
