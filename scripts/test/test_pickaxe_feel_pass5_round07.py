"""Pickaxe feel pass 5 round 7: descending in the air floats the carry a little (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round07AirFall(unittest.TestCase):
    def test_air_fall_float(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_FALL = 0.025", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local fall = if isFiniteNumber(st.fallSpeed) then math.clamp(st.fallSpeed / 22, 0, 1) else 0",
                  "local airFall = tonumber(PickaxeCarry.AIR_FALL) or 0.025",
                  "lift = lift + air * fall * airFall * carryWeight"):
            self.assertIn(s, feel)
if __name__ == "__main__":
    unittest.main()
