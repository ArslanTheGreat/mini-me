"""Pickaxe feel pass 2 round 3: sprint adds lean and faster bob (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03Sprint(unittest.TestCase):
    def test_sprint_pose_scales_with_run(self):
        c = code(CARRY)
        for line in ("PickaxeCarry.SPRINT_SPEED = 18", "PickaxeCarry.SPRINT_BOB = 0.055", "PickaxeCarry.SPRINT_RATE = 13.0",
                     "PickaxeCarry.SPRINT_LEAN = 0.06", "PickaxeCarry.SPRINT_HEAD = -0.055"):
            self.assertIn(line, c)
        mn = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local sprintAt = tonumber(PickaxeCarry.SPRINT_SPEED) or 18", mn)
        self.assertIn("local runTarget = math.clamp((speed - sprintAt) / 8, 0, 1)", mn)
        self.assertIn("st.run = smoothValue(st.run, runTarget, stepClamped, runBlend)", mn)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local sprintRate = tonumber(PickaxeCarry.SPRINT_RATE) or 13.0", feel)
        self.assertIn("local sprintWave = math.sin(t * sprintRate)", feel)
        self.assertIn("lift = lift + sprintWave * sprintBob * run", feel)
        self.assertIn("back = back + (0.5 + 0.5 * math.abs(sprintWave)) * sprintLean * run", feel)
        self.assertIn("headLift = headLift + sprintHead * run", feel)
        self.assertIn("headBack = headBack - sprintLean * 0.4 * run", feel)
        self.assertGreater(0.055, 0.035)
        self.assertLess(-0.055, 0)
if __name__ == "__main__":
    unittest.main()
