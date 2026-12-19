"""Pass 56 round 04: click and prompt acquire per-player hold and closed uses busy guard."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s=H.text(p)
            for needle in (
                'acquireHold(player, model)',
                'closedBusy = releaseHold(player, previous.who)',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
