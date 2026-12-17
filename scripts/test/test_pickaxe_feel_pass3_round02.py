"""Pickaxe feel pass 3 round 2: backpedal pulls the carry inward (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02Backpedal(unittest.TestCase):
    def test_backpedal_pull(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.BACK_SPEED = 3", "PickaxeCarry.BACK_PULL = 0.08", "PickaxeCarry.BACK_BLEND = 0.14"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local forwardSpeed = 0", motion)
        self.assertIn("local fwdSpeed = (dx * lx + dz * lz) / stepClamped", motion)
        self.assertIn("forwardSpeed = fwdSpeed", motion)
        self.assertIn("local backTarget = math.clamp((-forwardSpeed - backAt) / 4, 0, 1)", motion)
        self.assertIn("st.back = smoothValue(st.back, backTarget, stepClamped, backBlend)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local backpedal = if isFiniteNumber(st.back) then math.clamp(st.back, 0, 1) else 0", feel)
        self.assertIn("local pull = backpedal * backPull * carryWeight", feel)
        self.assertIn("pull = pull, backpedal = backpedal", feel)
        basis = c[c.index("local function carryBasis"):c.index("local function resolve")]
        self.assertIn("local pull = if feel and isFiniteNumber(feel.pull) then math.clamp(feel.pull, -0.2, 0.2) else 0", basis)
        self.assertIn("safeOffset.Z + back - pull", basis)
        self.assertIn('character:SetAttribute("HG_PickCarryBack", math.floor((feel and feel.backpedal or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryBack", nil)', c)
        self.assertIn("back = 0,", c)
        self.assertAlmostEqual((8 - 3) / 4, 1.25, places=6)
if __name__ == "__main__":
    unittest.main()
