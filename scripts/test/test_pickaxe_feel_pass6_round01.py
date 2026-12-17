"""Pickaxe feel pass 6 round 1: dropping from sprint to walk settles the carry (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01RunSettle(unittest.TestCase):
    def test_run_to_walk_settle_dip(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.SETTLE_DIP = 0.016", "PickaxeCarry.SETTLE_BLEND = 0.14"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local priorRunTarget = st.lastRunTarget",
                  "local settleBlend = tonumber(PickaxeCarry.SETTLE_BLEND) or 0.14",
                  "local runDrop = isFiniteNumber(priorRunTarget) and runTarget < priorRunTarget - 0.05 and walkTarget > 0.2",
                  "if runDrop then", "st.runSettle = 1",
                  "st.runSettle = smoothValue(st.runSettle, 0, stepClamped, settleBlend)"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local runSettle = if isFiniteNumber(st.runSettle) then math.clamp(st.runSettle, 0, 1) else 0",
                  "local settleDip = tonumber(PickaxeCarry.SETTLE_DIP) or 0.016",
                  "dip = dip + runSettle * settleDip * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarrySettle", math.floor((feel and feel.settle or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarrySettle", nil)', c)
        self.assertIn("runSettle = 0,", c)
if __name__ == "__main__":
    unittest.main()
