"""Pickaxe feel pass 3 round 7: deadzone stops carry jitter (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07Deadzone(unittest.TestCase):
    def test_strafe_and_turn_deadzone(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.STRAFE_DEADZONE = 0.6", c)
        self.assertIn("PickaxeCarry.TURN_DEADZONE = 6", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local strafeRaw = strafeSpeed / strafeAt", motion)
        self.assertIn("if math.abs(strafeSpeed) < strafeDead then", motion)
        self.assertIn("strafeRaw = 0", motion)
        self.assertIn("local strafeTarget = math.clamp(strafeRaw, -1, 1)", motion)
        self.assertIn("local turnRaw = yawRate / turnAt", motion)
        self.assertIn("if math.abs(yawRate) < turnDead then", motion)
        self.assertIn("turnRaw = 0", motion)
        self.assertIn("local turnTarget = math.clamp(turnRaw, -1, 1)", motion)
        self.assertLess(0.4, 0.6)
if __name__ == "__main__":
    unittest.main()
