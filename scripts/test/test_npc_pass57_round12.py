"""Pass 57 round 12: Guidance server queue cancels clear and drops duplicates safely."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                'local function dropHintQueue(player: Player)',
                'hintQueues[player] = nil',
                'hintToken[player] = (hintToken[player] or 0) + 1',
                'dropHintQueue(player)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
