"""Pickaxe feel pass 7 round 8: sprint adds extra turn exit counter-sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08TurnExitRun(unittest.TestCase):
    def test_turn_exit_run_boost(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.TURN_EXIT_RUN = 0.5", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local turnExitRun = tonumber(PickaxeCarry.TURN_EXIT_RUN) or 0.5",
                  "side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * run * turnExitRun * carryWeight"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnExitSway * carryWeight"),
                        feel.index("local turnExitRun = tonumber(PickaxeCarry.TURN_EXIT_RUN) or 0.5"))
        self.assertLess(feel.index("local turnExitRun = tonumber(PickaxeCarry.TURN_EXIT_RUN) or 0.5"),
                        feel.index("local strafeSettle = if isFiniteNumber(st.strafeSettle)"))
if __name__ == "__main__":
    unittest.main()
