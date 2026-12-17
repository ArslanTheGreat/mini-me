"""Pickaxe feel pass 8 round 3: sprint strafe lean boost (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round03StrafeRunLean(unittest.TestCase):
    def test_strafe_run_lean_boost(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.STRAFE_RUN_LEAN = 0.35", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local strafeRunLean = tonumber(PickaxeCarry.STRAFE_RUN_LEAN) or 0.35",
                  "side = side + strafe * run * strafeRunLean * strafeLean * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side + strafePush * (if isFiniteNumber(st.lastStrafeSign) then st.lastStrafeSign else 0) * strafePushSway * carryWeight"),
                        feel.index("local strafeRunLean = tonumber(PickaxeCarry.STRAFE_RUN_LEAN)"))
        self.assertLess(feel.index("side = side + strafe * run * strafeRunLean * strafeLean * carryWeight"),
                        feel.index("local swingLean = if isFiniteNumber(st.swingLean)"))
if __name__ == "__main__":
    unittest.main()
