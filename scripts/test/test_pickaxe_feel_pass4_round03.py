"""Pickaxe feel pass 4 round 3: accel lag pulls the carry back (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03AccelLag(unittest.TestCase):
    def test_acceleration_lags_carry(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.ACCEL_SPEED = 24", "PickaxeCarry.ACCEL_SWAY = 0.03", "PickaxeCarry.ACCEL_BLEND = 0.12", "PickaxeCarry.ACCEL_DEADZONE = 4"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local accel = 0", motion)
        self.assertIn("if isFiniteNumber(st.lastSpeed) then", motion)
        self.assertIn("accel = (speed - st.lastSpeed) / stepClamped", motion)
        self.assertIn("st.lastSpeed = speed", motion)
        self.assertIn("local accelRaw = 0", motion)
        self.assertIn("if math.abs(accel) > accelDead then", motion)
        self.assertIn("accelRaw = math.clamp(accel / accelAt, -1, 1)", motion)
        self.assertIn("st.accel = smoothValue(st.accel, accelRaw, stepClamped, accelBlend)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local accel = if isFiniteNumber(st.accel) then math.clamp(st.accel, -1, 1) else 0", feel)
        self.assertIn("local accelSway = tonumber(PickaxeCarry.ACCEL_SWAY) or 0.03", feel)
        self.assertIn("back = back + accel * accelSway * carryWeight", feel)
        self.assertIn("accel = accel", feel)
        self.assertIn('character:SetAttribute("HG_PickCarryAccel", math.floor((feel and feel.accel or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryAccel", nil)', c)
        self.assertIn("accel = 0,", c)
        self.assertIn("lastSpeed = nil,", c)
if __name__ == "__main__":
    unittest.main()
