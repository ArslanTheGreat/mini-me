"""Pass 57 round 01: TalkBox gates talk prompts while a panel is open."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'local heldTalkPrompts = {}',
                'local function refreshTalkPrompts()',
                'return panelOpen()',
                'prompt.Enabled = false',
                'local function watch()\n\t-- Pass 57 targets 1 and 2: run the prompt gate even while the talk box is closed.\n\tpcall(function()\n\t\trefreshTalkPrompts()\n\tend)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
