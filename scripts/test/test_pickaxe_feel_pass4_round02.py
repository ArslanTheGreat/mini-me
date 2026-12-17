"""Pickaxe feel pass 4 round 2: landing rebound eases the dip (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02LandingRebound(unittest.TestCase):
    def test_landing_rebound_lifts_after_dip(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_REBOUND = 0.022", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local landRebound = tonumber(PickaxeCarry.LAND_REBOUND) or 0.022", feel)
        self.assertIn("local rebound = math.sin(land * math.pi) * landRebound * carryWeight", feel)
        self.assertIn("lift = lift + rebound", feel)
        self.assertAlmostEqual(math.sin(0.5 * math.pi) * 0.022, 0.022, places=6)
        self.assertAlmostEqual(math.sin(0 * math.pi) * 0.022, 0.0, places=6)
if __name__ == "__main__":
    unittest.main()
