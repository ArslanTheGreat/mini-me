"""Pickaxe feel pass 3 round 4: sharp pivot dips the carry (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04Pivot(unittest.TestCase):
    def test_pivot_dip(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.PIVOT_AT = 45", "PickaxeCarry.PIVOT_DIP = 0.025", "PickaxeCarry.PIVOT_BLEND = 0.10"):
            self.assertIn(s, c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local pivotTarget = math.clamp((math.abs(yawRate) - pivotAt) / 120, 0, 1) * (1 - math.min(1, speed / 4))", motion)
        self.assertIn("st.pivot = smoothValue(st.pivot, pivotTarget, stepClamped, pivotSeconds)", motion)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local pivot = if isFiniteNumber(st.pivot) then math.clamp(st.pivot, 0, 1) else 0", feel)
        self.assertIn("local dip = pivot * pivotDip * carryWeight", feel)
        self.assertIn("dip = dip, pivot = pivot", feel)
        basis = c[c.index("local function carryBasis"):c.index("local function resolve")]
        self.assertIn("local dip = if feel and isFiniteNumber(feel.dip) then math.clamp(feel.dip, -0.15, 0.15) else 0", basis)
        self.assertIn("safeOffset.Y + lift - dip", basis)
        self.assertIn('character:SetAttribute("HG_PickCarryPivot", math.floor((feel and feel.pivot or 0) * 100) / 100)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryPivot", nil)', c)
        self.assertIn("pivot = 0,", c)
        self.assertAlmostEqual(0.6 * 0.025, 0.015, places=6)
if __name__ == "__main__":
    unittest.main()
