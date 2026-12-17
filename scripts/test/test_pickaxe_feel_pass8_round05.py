"""Pickaxe feel pass 8 round 5: landing head dip (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05LandingHead(unittest.TestCase):
    def test_landing_head_dip(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_HEAD = 0.03", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local landHead = tonumber(PickaxeCarry.LAND_HEAD) or 0.03",
                  "headLift = headLift - land * landHead * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("\tdip = dip + landDrop"), feel.index("local landHead = tonumber(PickaxeCarry.LAND_HEAD)"))
        self.assertLess(feel.index("headLift = headLift - land * landHead * carryWeight"),
                        feel.index("local accelOut = accel"))
if __name__ == "__main__":
    unittest.main()
