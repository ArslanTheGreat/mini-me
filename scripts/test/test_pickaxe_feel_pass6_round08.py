"""Pickaxe feel pass 6 round 8: idle drift fades while moving (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08IdleDriftCut(unittest.TestCase):
    def test_idle_drift_fades_with_motion(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.IDLE_DRIFT_MOVE_CUT = 0.7", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local idleDriftMoveCut = tonumber(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) or 0.7",
                  "local driftCut = math.clamp(1 - (pace + run) * idleDriftMoveCut, 0.2, 1)",
                  "side = side + idleDrift * carryWeight * driftCut",
                  "bend = bend + idleBend * carryWeight * driftCut"):
            self.assertIn(s, feel)
if __name__ == "__main__":
    unittest.main()
