"""Pickaxe feel pass 5 round 6: pivot dip recovers on its own slower blend (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06PivotRecover(unittest.TestCase):
    def test_pivot_uses_recover_blend(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.PIVOT_RECOVER = 0.16", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local pivotRecover = tonumber(PickaxeCarry.PIVOT_RECOVER) or 0.16",
                  "local pivotSeconds = if (isFiniteNumber(st.pivot) and st.pivot > pivotTarget) then pivotRecover else pivotBlend",
                  "st.pivot = smoothValue(st.pivot, pivotTarget, stepClamped, pivotSeconds)"):
            self.assertIn(s, motion)
        self.assertNotIn("st.pivot = smoothValue(st.pivot, pivotTarget, stepClamped, pivotBlend)", motion)
if __name__ == "__main__":
    unittest.main()
