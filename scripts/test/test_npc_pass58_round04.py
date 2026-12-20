"""Pass 58 round 04: the gap stays 3 seconds and a cleared token stops the pending task."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                'local HINT_GAP_SECONDS = 3',
                'task.delay(HINT_GAP_SECONDS, function()',
                '-- Pass 58 target 1: a clear during the 3 second gap cancels the rest',
                'local function clearHint(player: Player)',
                'hintQueues[player] = nil\n\thintBusy[player] = nil\n\thintToken[player] = (hintToken[player] or 0) + 1',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
