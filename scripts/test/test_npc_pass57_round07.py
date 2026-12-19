"""Pass 57 round 07: TalkBox restores talk prompt when same-key prompt hides."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'promptService.PromptHidden:Connect(function(prompt)',
                'if otherKeyPrompts[prompt] then',
                'otherKeyPrompts[prompt] = nil',
                'refreshTalkPrompts()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
