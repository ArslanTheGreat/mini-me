"""Pass 56 round 18: arrival on player spot skips rest and moves to next."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            for needle in (
                'if playerAtPoint(target, 2.5) then',
                'entry.humanoid:MoveTo(entry.waypoints[entry.index])',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
