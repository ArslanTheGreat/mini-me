"""Pickaxe feel pass 5 round 8: idle breathing fades while moving (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08IdleMoveCut(unittest.TestCase):
    def test_idle_breath_fades_with_motion(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.IDLE_MOVE_CUT = 0.6", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in ("local idleMoveCut = tonumber(PickaxeCarry.IDLE_MOVE_CUT) or 0.6",
                  "local idleCut = math.clamp(1 - (pace + run) * idleMoveCut, 0.2, 1)",
                  "idle = idle * idleCut"):
            self.assertIn(s, feel)
        self.assertLess(feel.index("idle = idle * idleCut"), feel.index("local lift = idle"))
if __name__ == "__main__":
    unittest.main()
