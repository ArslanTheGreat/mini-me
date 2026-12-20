"""Pass 58 round 05: GuidanceHud clearHints hides the banner and empties the queue."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 1: a clear cancels the visible banner and every queued hint, with no ghost.',
                'local function clearHints()',
                'hintQueue = {}',
                'hintSerial += 1',
                'hintBanner.Text = ""',
                'hintBanner.Visible = false',
                'gui:SetAttribute("HintText", "")',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
