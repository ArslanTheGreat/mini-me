"""Pickaxe feel pass 3 round 3: turn lag banks the carry (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03Turn(unittest.TestCase):
    def test_turn_bank_and_head_lag(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.TURN_SPEED = 120", "PickaxeCarry.TURN_SWAY = 0.06", "PickaxeCarry.TURN_HEAD = 0.05", "PickaxeCarry.TURN_BLEND = 0.16"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local yawRate = 0", motion)
        self.assertIn("local crossY = prevLook.X * look.Z - prevLook.Z * look.X", motion)
        self.assertIn("local dotY = prevLook.X * look.X + prevLook.Z * look.Z", motion)
        self.assertIn("local stepAngle = math.atan2(crossY, dotY) * 180 / math.pi", motion)
        self.assertIn("st.lastTorsoLook = look", motion)
        self.assertIn("st.turn = smoothValue(st.turn, turnTarget, stepClamped, turnBlend)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local turn = if isFiniteNumber(st.turn) then math.clamp(st.turn, -1, 1) else 0", feel)
        self.assertIn("local bank = turn * turnSway * carryWeight", feel)
        self.assertIn("local lag = -turn * turnHead * carryWeight", feel)
        self.assertIn("side = side + bank", feel)
        self.assertIn("bend = bend + lag", feel)
        self.assertIn("bank = bank, lag = lag, turn = turn", feel)
        self.assertIn('character:SetAttribute("HG_PickCarryTurn", math.floor((feel and feel.turn or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryTurn", nil)', c)
        self.assertIn("turn = 0,", c)
        self.assertIn("lastTorsoLook = nil", c)
        self.assertAlmostEqual((90 / (1 / 60)) / 120, 45.0, places=6)
if __name__ == "__main__":
    unittest.main()
