"""Pickaxe feel pass 2 round 4: jumping tucks the shoulder carry (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04Jump(unittest.TestCase):
    def test_airborne_tucks_handle_and_head(self):
        c = code(CARRY)
        for line in ("PickaxeCarry.AIR_TUCK = 0.10", "PickaxeCarry.AIR_HEAD = 0.08", "PickaxeCarry.AIR_BLEND = 0.16"):
            self.assertIn(line, c)
        mn = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("string.find(rawState, \"Jumping\", 1, true)", mn)
        self.assertIn("string.find(rawState, \"Freefall\", 1, true)", mn)
        self.assertIn("rise > 8", mn)
        self.assertIn("local airTarget = if airborne then 1 else 0", mn)
        self.assertIn("local airBlend = tonumber(PickaxeCarry.AIR_BLEND) or 0.16", mn)
        self.assertIn("st.air = smoothValue(st.air, airTarget, stepClamped, airBlend)", mn)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local airTuck = tonumber(PickaxeCarry.AIR_TUCK) or 0.10", feel)
        self.assertIn("lift = lift - airTuck * air", feel)
        self.assertIn("back = back + airTuck * 0.35 * air", feel)
        self.assertIn("headLift = headLift + airHead * air", feel)
        self.assertIn("headBack = headBack + airHead * 0.5 * air", feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("feel.air > 0.5 then \"air\"", step)
if __name__ == "__main__":
    unittest.main()
