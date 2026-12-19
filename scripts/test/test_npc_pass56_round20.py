"""Pass 56 round 20: TownFolk walkers inherit the occupied-spot guard through People.walkLoop."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TownFolk"):
            s=H.text(p)
            self.assertIn("People.walkLoop(model, loopPath", s, p)
        for p in H.pair("People"):
            s=H.text(p)
            self.assertIn("local function playerAtPoint(point: Vector3?, radius: number): boolean", s, p)
            self.assertIn("if playerAtPoint(target, 2.5) then", s, p)
            self.assertIn("if entry.playerWait > 1.2 then", s, p)
if __name__ == "__main__":
    unittest.main()
