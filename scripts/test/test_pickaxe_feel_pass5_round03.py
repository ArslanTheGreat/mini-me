"""Pickaxe feel pass 5 round 3: strafe reversal accents the side sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03StrafeFlip(unittest.TestCase):
    def test_strafe_flip_accent(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.STRAFE_FLIP = 0.022", "PickaxeCarry.STRAFE_FLIP_BLEND = 0.08"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local strafeFlipBlend = tonumber(PickaxeCarry.STRAFE_FLIP_BLEND) or 0.08",
                  "local strafeSign = if strafeTarget > 0.15 then 1 elseif strafeTarget < -0.15 then -1 else 0",
                  "if strafeSign ~= 0 and priorSign ~= nil and strafeSign ~= priorSign then",
                  "st.strafeFlip = 1",
                  "st.strafeFlip = smoothValue(st.strafeFlip, 0, stepClamped, strafeFlipBlend)",
                  "st.lastStrafeSign = strafeSign"):
            self.assertIn(s, motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local strafeFlip = if isFiniteNumber(st.strafeFlip) then math.clamp(st.strafeFlip, 0, 1) else 0",
                  "local strafeFlipSway = tonumber(PickaxeCarry.STRAFE_FLIP) or 0.022",
                  "side = side + strafeFlip * (if strafe >= 0 then 1 else -1) * strafeFlipSway * carryWeight"):
            self.assertIn(s, feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryFlip", math.floor((feel and feel.flip or 0) * 100) / 100)', step)
        self.assertIn('character:SetAttribute("HG_PickCarryFlip", nil)', c)
        self.assertIn("strafeFlip = 0,", c)
        self.assertIn("lastStrafeSign = nil,", c)
if __name__ == "__main__":
    unittest.main()
