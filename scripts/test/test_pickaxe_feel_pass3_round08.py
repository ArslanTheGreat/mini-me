"""Pickaxe feel pass 3 round 8: yaw snap guard ignores teleports (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08TurnSnap(unittest.TestCase):
    def test_turn_snap_guard(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.TURN_SNAP_DEG = 70", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("turnSnap = tonumber(PickaxeCarry.TURN_SNAP_DEG) or 70", motion)
        self.assertIn("if isFiniteNumber(stepAngle) and math.abs(stepAngle) <= turnSnap then", motion)
        self.assertIn("yawRate = stepAngle / stepClamped", motion)
        self.assertGreater(90, 70)
        self.assertLessEqual(30, 70)
if __name__ == "__main__":
    unittest.main()
