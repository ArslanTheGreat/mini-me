"""Pickaxe feel pass 6 round 7: stopping a backpedal settles the carry (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07BackSettle(unittest.TestCase):
    def test_backpedal_stop_settle(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.BACK_SETTLE = 0.016", "PickaxeCarry.BACK_SETTLE_BLEND = 0.10"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local backSettleBlend = tonumber(PickaxeCarry.BACK_SETTLE_BLEND) or 0.10",
                  "if isFiniteNumber(st.lastBack) and st.lastBack > 0.15 and backNow < 0.05 then",
                  "st.backSettle = 1",
                  "st.backSettle = smoothValue(st.backSettle, 0, stepClamped, backSettleBlend)"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local backSettle = if isFiniteNumber(st.backSettle) then math.clamp(st.backSettle, 0, 1) else 0",
                  "local backSettlePush = tonumber(PickaxeCarry.BACK_SETTLE) or 0.016",
                  "back = back + backSettle * backSettlePush * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryBackSettle", math.floor((feel and feel.backSettle or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryBackSettle", nil)', c)
        self.assertIn("backSettle = 0,", c)
if __name__ == "__main__":
    unittest.main()
