"""Pickaxe feel pass 5 round 5: starting a backpedal lifts the carry once (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05BackStart(unittest.TestCase):
    def test_backpedal_start_accent(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.BACK_START = 0.02", "PickaxeCarry.BACK_START_BLEND = 0.10"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local backStartBlend = tonumber(PickaxeCarry.BACK_START_BLEND) or 0.10",
                  "local backNow = if isFiniteNumber(st.back) then st.back else 0",
                  "if backNow > 0.15 and not (isFiniteNumber(st.lastBack) and st.lastBack > 0.15) then",
                  "st.backStart = 1",
                  "st.backStart = smoothValue(st.backStart, 0, stepClamped, backStartBlend)",
                  "st.lastBack = backNow"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local backStart = if isFiniteNumber(st.backStart) then math.clamp(st.backStart, 0, 1) else 0",
                  "local backStartLift = tonumber(PickaxeCarry.BACK_START) or 0.02",
                  "lift = lift - backStart * backStartLift * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryBackStart", math.floor((feel and feel.backStart or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryBackStart", nil)', c)
        self.assertIn("backStart = 0,", c)
        self.assertIn("lastBack = nil,", c)
if __name__ == "__main__":
    unittest.main()
