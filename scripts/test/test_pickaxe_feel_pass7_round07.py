"""Pickaxe feel pass 7 round 7: moving landings damp the rebound (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07LandingReboundMoveCut(unittest.TestCase):
    def test_rebound_damped_by_motion(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_REBOUND_MOVE_CUT = 0.4", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local rebound = math.sin(land * math.pi) * landRebound * carryWeight",
                  "local reboundMoveCut = tonumber(PickaxeCarry.LAND_REBOUND_MOVE_CUT) or 0.4",
                  "rebound = rebound * math.clamp(1 - (pace + run) * reboundMoveCut, 0.5, 1)",
                  "lift = lift + rebound"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("local rebound = math.sin(land * math.pi)"), feel.index("local reboundMoveCut = tonumber(PickaxeCarry.LAND_REBOUND_MOVE_CUT)"))
        self.assertLess(feel.index("rebound = rebound * math.clamp(1 - (pace + run) * reboundMoveCut, 0.5, 1)"), feel.index("lift = lift + rebound"))
if __name__ == "__main__":
    unittest.main()
