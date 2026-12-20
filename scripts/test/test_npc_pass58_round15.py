"""Pass 58 round 15: PromptShown holds a talk prompt while the shared E cooldown is active."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'if talkPromptGateBlocked or otherKeyCooling() then\n\t\t\t\t\tholdTalkPrompt(prompt)',
                'elseif sharesTalkKey(prompt) then\n\t\t\t\totherKeyPrompts[prompt] = true\n\t\t\t\trefreshTalkPrompts()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
