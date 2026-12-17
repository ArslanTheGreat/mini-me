"""Pickaxe feel pass 2 round 1: idle shoulder carry breathes (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round01Idle(unittest.TestCase):
    def test_idle_breath_lifts_shoulder_carry(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.IDLE_BREATH = 0.012", c)
        self.assertIn("PickaxeCarry.IDLE_RATE = 1.8", c)
        self.assertIn("function PickaxeCarry.idleLift(clock: number): number", c)
        fn = c[c.index("function PickaxeCarry.idleLift"):c.index("local function feelPose")]
        self.assertIn("local t = if isFiniteNumber(clock) then clock else 0", fn)
        self.assertIn("math.sin(t * rate) * math.clamp(amp, 0, 0.05)", fn)
        self.assertIn("tonumber(PickaxeCarry.IDLE_BREATH) or 0.012", fn)
        self.assertIn("tonumber(PickaxeCarry.IDLE_RATE) or 1.8", fn)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("PickaxeCarry.idleLift(t)", feel)
        basis = c[c.index("local function carryBasis"):c.index("local function resolve")]
        self.assertIn("math.clamp(feel.lift, -0.25, 0.25)", basis)
        self.assertIn("safeOffset = Vector3.new(safeOffset.X + side", basis)
        self.assertIn("safeOffset.Y + lift", basis)
        self.assertIn("safeOffset.Z + back", basis)
        self.assertIn("headAxis = (headAxis + Vector3.new(bend, headLift, headBack)).Unit", basis)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local feel = feelPose(st, os.clock(), weight)", step)
        self.assertIn("local carryC0 = carryBasis(st.arm.CFrame, st.torso.CFrame, feel)", step)
        amp = 0.012
        self.assertAlmostEqual(0.0, math.sin(0.0 * 1.8) * amp, places=6)
        self.assertAlmostEqual(amp, math.sin((math.pi / 2) / 1.8 * 1.8) * amp, places=6)
        self.assertLessEqual(abs(math.sin(123.0 * 1.8) * amp), 0.05)
if __name__ == "__main__":
    unittest.main()
