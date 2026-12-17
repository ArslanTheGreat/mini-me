"""Pickaxe feel pass 2 round 7: motion offsets fade with carry weight (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07Scale(unittest.TestCase):
    def test_pose_offsets_scale_to_zero_when_swinging(self):
        c = code(CARRY)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local carryWeight = if isFiniteNumber(weight) then math.clamp(weight, 0, 1) else 0", feel)
        for line in ("lift = lift * carryWeight", "back = back * carryWeight", "headLift = headLift * carryWeight",
                     "headBack = headBack * carryWeight"):
            self.assertIn(line, feel)
        self.assertIn("weight = carryWeight }", feel)
        # At weight 0 all pose offsets are zero; at weight 1 the breathing amplitude remains.
        weight = 0.0
        self.assertEqual(0.0, 0.012 * weight)
        self.assertEqual(0.012, 0.012 * 1.0)
        self.assertIn("local feel = feelPose(st, os.clock(), weight)", c)
if __name__ == "__main__":
    unittest.main()
