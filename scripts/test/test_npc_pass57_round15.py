"""Pass 57 round 15: GuidanceHud queues next after hint timer with no overlap."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            for needle in (
                'local HINT_SHOW_SECONDS = 2.6',
                'if hintSerial ~= serial then',
                'hintBanner.Visible = false',
                'hintBusy = false',
                'showNextHint()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
