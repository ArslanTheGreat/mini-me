"""Pass 57 round 02: TalkBox PromptShown defers a talk prompt during card page."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'promptService.PromptShown:Connect(function(prompt)',
                'if isTalkPrompt(prompt) then',
                'holdTalkPrompt(prompt)',
                'refreshTalkPrompts()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
