"""Pass 56 round 16: playerAtPoint scans live player roots near a waypoint."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            for needle in (
                'local function playerAtPoint(point: Vector3?, radius: number): boolean',
                'math.abs(pos.Y - point.Y) <= 3.5',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
