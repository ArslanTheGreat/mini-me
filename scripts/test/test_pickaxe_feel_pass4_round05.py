"""Pickaxe feel pass 4 round 5: sprint ramps on its own slower blend (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05SprintBlend(unittest.TestCase):
    def test_run_uses_run_blend(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RUN_BLEND = 0.20", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local runBlend = tonumber(PickaxeCarry.RUN_BLEND) or 0.20", motion)
        self.assertIn("st.run = smoothValue(st.run, runTarget, stepClamped, runBlend)", motion)
        self.assertNotIn("st.run = smoothValue(st.run, runTarget, stepClamped, blend)", motion)
        self.assertIn("if not isFiniteNumber(runBlend) or runBlend <= 0 then", motion)
if __name__ == "__main__":
    unittest.main()
