"""Pass 57 round 11: Guidance server queue shows the second hint next after gap."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                'task.delay(HINT_GAP_SECONDS, function()',
                'if hintToken[player] ~= token then',
                'hintBusy[player] = nil',
                'flushHint(player)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
