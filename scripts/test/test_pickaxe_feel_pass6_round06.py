"""Pickaxe feel pass 6 round 6: air strafing leans the carry a little (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06AirStrafeLean(unittest.TestCase):
    def test_air_strafe_lean(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_STRAFE_LEAN = 0.02", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local airStrafeLean = tonumber(PickaxeCarry.AIR_STRAFE_LEAN) or 0.02",
                  "side = side + strafe * air * airStrafeLean * carryWeight"):
            self.assertIn(s, feel)
if __name__ == "__main__":
    unittest.main()
