"""Pickaxe feel pass 8 round 6: rising air head set (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06AirRiseHead(unittest.TestCase):
    def test_rising_air_head(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_RISE_HEAD = 0.02", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("lift = lift + air * fall * airFall * carryWeight",
                  "local rise = if isFiniteNumber(st.fallSpeed) then math.clamp(-st.fallSpeed / 22, 0, 1) else 0",
                  "local airRiseHead = tonumber(PickaxeCarry.AIR_RISE_HEAD) or 0.02",
                  "headBack = headBack - air * rise * airRiseHead * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + air * fall * airFall * carryWeight"),
                        feel.index("local rise = if isFiniteNumber(st.fallSpeed)"))
        self.assertLess(feel.index("headBack = headBack - air * rise * airRiseHead * carryWeight"),
                        feel.index("local backStart = if isFiniteNumber(st.backStart)"))
if __name__ == "__main__":
    unittest.main()
