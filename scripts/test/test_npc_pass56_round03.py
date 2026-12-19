"""Pass 56 round 03: release only clears line and face when last holder closes."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s=H.text(p)
            for needle in (
                'local function releaseHold(player, model): boolean',
                'if not busy then',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
