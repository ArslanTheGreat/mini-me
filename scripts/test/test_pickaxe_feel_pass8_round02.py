"""Pickaxe feel pass 8 round 2: sprint head drop (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02SprintHeadDrop(unittest.TestCase):
    def test_sprint_head_drop(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SPRINT_HEAD_DROP = 0.010", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local sprintHeadDrop = tonumber(PickaxeCarry.SPRINT_HEAD_DROP) or 0.010",
                  "headBack = headBack - run * sprintHeadDrop * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack - pace * walkHead * carryWeight"),
                        feel.index("local sprintHeadDrop = tonumber(PickaxeCarry.SPRINT_HEAD_DROP)"))
        self.assertLess(feel.index("headBack = headBack - run * sprintHeadDrop * carryWeight"),
                        feel.index("local walkPush = if isFiniteNumber(st.walkPush)"))
if __name__ == "__main__":
    unittest.main()
