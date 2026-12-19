"""Pass 56 round 07: heartbeat cleanup drops unloaded walkers with walkerAlive."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            for needle in (
                'if not walkerAlive(entry) then',
                'table.remove(tracked, index)',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
