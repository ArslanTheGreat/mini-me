"""Pass 58 round 01: Guidance clearHint cancels Q_NpcHint and the queue together."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 1: a clear during the 3 second gap cancels the rest',
                'local function clearHint(player: Player)',
                'setIf(player, "Q_NpcHint", "")',
                'dropHintQueue(player)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
