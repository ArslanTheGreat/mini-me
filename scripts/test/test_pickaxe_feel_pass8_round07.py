"""Pickaxe feel pass 8 round 7: walking bob damped in the air (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07AirWalkCut(unittest.TestCase):
    def test_air_walk_cut(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_WALK_CUT = 0.5", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local airWalkCut = tonumber(PickaxeCarry.AIR_WALK_CUT) or 0.5",
                  "lift = lift - walkWave * walkBob * pace * air * airWalkCut * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack * carryWeight"),
                        feel.index("local airWalkCut = tonumber(PickaxeCarry.AIR_WALK_CUT)"))
        self.assertLess(feel.index("lift = lift - walkWave * walkBob * pace * air * airWalkCut * carryWeight"),
                        feel.index("local walkLean = tonumber(PickaxeCarry.WALK_LEAN)"))
if __name__ == "__main__":
    unittest.main()
