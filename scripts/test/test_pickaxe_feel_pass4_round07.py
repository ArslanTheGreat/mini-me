"""Pickaxe feel pass 4 round 7: walk and sprint bob rates follow speed (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07BobRate(unittest.TestCase):
    def test_bob_rate_scales_with_speed(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_RATE_SPEED = 0.35", c)
        self.assertIn("PickaxeCarry.SPRINT_RATE_SPEED = 0.25", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local walkRateSpeed = tonumber(PickaxeCarry.WALK_RATE_SPEED) or 0.35", feel)
        self.assertIn("walkRate = walkRate + pace * walkRateSpeed", feel)
        self.assertIn("local sprintRateSpeed = tonumber(PickaxeCarry.SPRINT_RATE_SPEED) or 0.25", feel)
        self.assertIn("sprintRate = sprintRate + run * sprintRateSpeed", feel)
        self.assertLess(feel.index("walkRate = walkRate + pace * walkRateSpeed"), feel.index("local walkWave = math.sin(t * walkRate)"))
        self.assertLess(feel.index("sprintRate = sprintRate + run * sprintRateSpeed"), feel.index("local sprintWave = math.sin(t * sprintRate)"))
if __name__ == "__main__":
    unittest.main()
