"""Pickaxe feel pass 7 round 5: walking forward lean and head drop (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05WalkLean(unittest.TestCase):
    def test_walk_lean_and_head(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_LEAN = 0.010", c)
        self.assertIn("PickaxeCarry.WALK_HEAD = 0.008", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local walkLean = tonumber(PickaxeCarry.WALK_LEAN) or 0.010",
                  "local walkHead = tonumber(PickaxeCarry.WALK_HEAD) or 0.008",
                  "back = back + pace * walkLean * carryWeight",
                  "headBack = headBack - pace * walkHead * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack * carryWeight"), feel.index("local walkLean = tonumber(PickaxeCarry.WALK_LEAN)"))
        self.assertLess(feel.index("headBack = headBack - pace * walkHead * carryWeight"), feel.index("local walkPush = if isFiniteNumber(st.walkPush)"))
if __name__ == "__main__":
    unittest.main()
