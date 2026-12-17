"""Pickaxe feel pass 4 round 4: idle carry drifts on two slow axes (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round04IdleDrift(unittest.TestCase):
    def test_idle_drift_side_and_bend(self):
        c = code(CARRY)
        for s in ("PickaxeCarry.IDLE_DRIFT = 0.018", "PickaxeCarry.IDLE_DRIFT_RATE = 0.7", "PickaxeCarry.IDLE_DRIFT_BEND = 0.012"):
            self.assertIn(s, c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local idleDriftRate = tonumber(PickaxeCarry.IDLE_DRIFT_RATE) or 0.7", feel)
        self.assertIn("local idleDriftAmp = tonumber(PickaxeCarry.IDLE_DRIFT) or 0.018", feel)
        self.assertIn("local idleDrift = math.sin(t * idleDriftRate) * idleDriftAmp", feel)
        self.assertIn("local idleBendAmp = tonumber(PickaxeCarry.IDLE_DRIFT_BEND) or 0.012", feel)
        self.assertIn("local idleBend = math.cos(t * idleDriftRate) * idleBendAmp", feel)
        self.assertIn("side = side + idleDrift * carryWeight * driftCut", feel)
        self.assertIn("bend = bend + idleBend * carryWeight * driftCut", feel)
        self.assertLess(feel.index("local idleDrift = math.sin"), feel.index("side = side + idleDrift * carryWeight * driftCut"))
if __name__ == "__main__":
    unittest.main()
