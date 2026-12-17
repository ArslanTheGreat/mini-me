"""Pickaxe feel pass 7 round 2: strafing cuts landing dip further (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02LandingStrafeCut(unittest.TestCase):
    def test_landing_strafe_cut(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_STRAFE_CUT = 0.25", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local landMove = math.clamp(1 - (pace + run) * landMoveCut, 0.4, 1)",
                  "local landStrafeCut = tonumber(PickaxeCarry.LAND_STRAFE_CUT) or 0.25",
                  "local landStrafe = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0",
                  "landMove = landMove * math.clamp(1 - landStrafe * landStrafeCut, 0.5, 1)",
                  "local landDrop = land * landDip * carryWeight * landBoost * landMove"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("local landMove = math.clamp(1 - (pace + run) * landMoveCut, 0.4, 1)"),
                        feel.index("local landStrafeCut = tonumber(PickaxeCarry.LAND_STRAFE_CUT) or 0.25"))
        self.assertLess(feel.index("landMove = landMove * math.clamp(1 - landStrafe * landStrafeCut, 0.5, 1)"),
                        feel.index("local landDrop = land * landDip * carryWeight * landBoost * landMove"))
if __name__ == "__main__":
    unittest.main()
