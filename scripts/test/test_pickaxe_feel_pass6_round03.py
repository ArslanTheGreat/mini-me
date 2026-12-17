"""Pickaxe feel pass 6 round 3: ending a turn gives a small counter-sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03TurnExit(unittest.TestCase):
    def test_turn_exit_counter_sway(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.TURN_EXIT = 0.018", "PickaxeCarry.TURN_EXIT_BLEND = 0.10"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local turnExitBlend = tonumber(PickaxeCarry.TURN_EXIT_BLEND) or 0.10",
                  "if isFiniteNumber(st.turn) and math.abs(st.turn) > 0.25 and math.abs(turnTarget) < 0.1 then",
                  "st.turnExit = 1",
                  "st.turnExit = smoothValue(st.turnExit, 0, stepClamped, turnExitBlend)",
                  "st.lastTurnSign = if math.abs(turnTarget) > 0.05 then (if turnTarget > 0 then 1 else -1) else (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0)"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local turnExit = if isFiniteNumber(st.turnExit) then math.clamp(st.turnExit, 0, 1) else 0",
                  "local turnExitSway = tonumber(PickaxeCarry.TURN_EXIT) or 0.018",
                  "side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnExitSway * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryTurnExit", math.floor((feel and feel.turnExit or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryTurnExit", nil)', c)
        self.assertIn("turnExit = 0,", c)
if __name__ == "__main__":
    unittest.main()
