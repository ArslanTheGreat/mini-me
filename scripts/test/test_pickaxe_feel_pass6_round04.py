"""Pickaxe feel pass 6 round 4: stopping a strafe settles the side sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04StrafeStop(unittest.TestCase):
    def test_strafe_stop_settle(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.STRAFE_STOP = 0.015", "PickaxeCarry.STRAFE_STOP_BLEND = 0.11"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local strafeSettleBlend = tonumber(PickaxeCarry.STRAFE_STOP_BLEND) or 0.11",
                  "local strafeNow = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0",
                  "if isFiniteNumber(st.lastStrafeMag) and st.lastStrafeMag > 0.2 and strafeNow < 0.1 then",
                  "st.strafeSettle = 1",
                  "st.strafeSettle = smoothValue(st.strafeSettle, 0, stepClamped, strafeSettleBlend)",
                  "st.lastStrafeMag = strafeNow"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local strafeSettle = if isFiniteNumber(st.strafeSettle) then math.clamp(st.strafeSettle, 0, 1) else 0",
                  "local strafeSettleSway = tonumber(PickaxeCarry.STRAFE_STOP) or 0.015",
                  "side = side + strafeSettle * (if isFiniteNumber(st.lastStrafeSign) then st.lastStrafeSign else 0) * strafeSettleSway * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryStrafeSettle", math.floor((feel and feel.strafeSettle or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryStrafeSettle", nil)', c)
        self.assertIn("strafeSettle = 0,", c)
        self.assertIn("lastStrafeMag = 0,", c)
if __name__ == "__main__":
    unittest.main()
