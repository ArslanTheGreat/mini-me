"""Pickaxe feel pass 5 round 2: turns at speed anticipate with a small carry lift (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02TurnLead(unittest.TestCase):
    def test_turn_lead_anticipation(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.TURN_LEAD = 0.03", "PickaxeCarry.TURN_LEAD_BLEND = 0.08"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local turnLeadBlend = tonumber(PickaxeCarry.TURN_LEAD_BLEND) or 0.08",
                  "local turnLeadTarget = math.clamp((math.abs(yawRate) - turnAt) / 120, 0, 1) * math.min(1, speed / 8)",
                  "st.turnLead = smoothValue(st.turnLead, turnLeadTarget, stepClamped, turnLeadBlend)"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local turnLead = if isFiniteNumber(st.turnLead) then math.clamp(st.turnLead, 0, 1) else 0",
                  "local turnLeadLift = tonumber(PickaxeCarry.TURN_LEAD) or 0.03",
                  "lift = lift - turnLead * turnLeadLift * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryTurnLead", math.floor((feel and feel.turnLead or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryTurnLead", nil)', c)
        self.assertIn("turnLead = 0,", c)
if __name__ == "__main__":
    unittest.main()
