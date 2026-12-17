"""Pickaxe feel pass 8 round 4: sprint turn bank boost (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04TurnRunSway(unittest.TestCase):
    def test_turn_run_sway_boost(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.TURN_RUN_SWAY = 0.4", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local turnRunSway = tonumber(PickaxeCarry.TURN_RUN_SWAY) or 0.4",
                  "side = side + turn * run * turnRunSway * turnSway * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("\tbend = bend + lag"), feel.index("local turnRunSway = tonumber(PickaxeCarry.TURN_RUN_SWAY)"))
        self.assertLess(feel.index("side = side + turn * run * turnRunSway * turnSway * carryWeight"),
                        feel.index("local turnExit = if isFiniteNumber(st.turnExit)"))
if __name__ == "__main__":
    unittest.main()
