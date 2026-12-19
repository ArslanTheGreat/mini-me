"""Pass 56 round 19: occupied skip clears stuck counters and pause holds outside."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            for needle in (
                'local targetBusy = playerAtPoint(currentTarget, 2.5)',
                'entry.playerWait > 1.2',
                'entry.stuckCycles = 0',
                'entry.pause = 1.2',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
