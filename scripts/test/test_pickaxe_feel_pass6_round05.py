"""Pickaxe feel pass 6 round 5: landing while moving cuts the dip depth (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05LandingMoveCut(unittest.TestCase):
    def test_landing_dip_cut_by_motion(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_MOVE_CUT = 0.35", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local landMoveCut = tonumber(PickaxeCarry.LAND_MOVE_CUT) or 0.35",
                  "local landMove = math.clamp(1 - (pace + run) * landMoveCut, 0.4, 1)",
                  "local landDrop = land * landDip * carryWeight * landBoost * landMove"):
            self.assertIn(s, feel)
if __name__ == "__main__":
    unittest.main()
