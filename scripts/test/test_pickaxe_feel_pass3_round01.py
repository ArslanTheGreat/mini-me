"""Pickaxe feel pass 3 round 1: strafe lean on the shoulder carry (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01Strafe(unittest.TestCase):
    def test_strafe_lean_bends_shoulder_carry(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.STRAFE_SPEED = 3", "PickaxeCarry.STRAFE_LEAN = 0.09", "PickaxeCarry.STRAFE_BEND = 0.05", "PickaxeCarry.STRAFE_BLEND = 0.12"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local strafeSpeed = 0", motion)
        self.assertIn("local sideSpeed = (dx * -lz + dz * lx) / stepClamped", motion)
        self.assertIn("st.strafe = smoothValue(st.strafe, strafeTarget, stepClamped, strafeBlend)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local strafe = if isFiniteNumber(st.strafe) then math.clamp(st.strafe, -1, 1) else 0", feel)
        self.assertIn("local side = strafe * strafeLean * carryWeight", feel)
        self.assertIn("local bend = -strafe * strafeBend * carryWeight", feel)
        self.assertIn("side = side, bend = bend, strafe = strafe", feel)
        basis = c[c.index("local function carryBasis"):c.index("local function resolve")]
        self.assertIn("local side = if feel and isFiniteNumber(feel.side) then math.clamp(feel.side, -0.25, 0.25) else 0", basis)
        self.assertIn("local bend = if feel and isFiniteNumber(feel.bend) then math.clamp(feel.bend, -0.2, 0.2) else 0", basis)
        self.assertIn("safeOffset = Vector3.new(safeOffset.X + side", basis)
        self.assertIn("safeOffset.Y + lift", basis)
        self.assertIn("safeOffset.Z + back", basis)
        self.assertIn("headAxis = (headAxis + Vector3.new(bend, headLift, headBack)).Unit", basis)
        self.assertIn('character:SetAttribute("HG_PickCarryStrafe", math.floor((feel and feel.strafe or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryStrafe", nil)', c)
        self.assertIn("strafe = 0,", c)
        self.assertAlmostEqual(0.5 * 0.09, 0.045, places=6)
if __name__ == "__main__":
    unittest.main()
