"""Pass 57 round 13: GuidanceHud shows one hint banner at a time with a queue."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            for needle in (
                'hintBanner.Name = "HintBanner"',
                'local hintQueue: { string } = {}',
                'local function showNextHint()',
                'if hintBusy or #hintQueue == 0 then',
                'hintBanner.Visible = true',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
