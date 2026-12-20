"""Pass 59 round 09: refreshTalkPrompts applies the held press once the prompt is restored in range."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            a=s.index('local function refreshTalkPrompts()')
            b=s.index('local okPromptService',a)
            block=s[a:b]
            for needle in (
                'local restoredPrompt = nil',
                'restoredPrompt = prompt',
                'if restoredPrompt then\n\t\tapplyPendingTalkPress(restoredPrompt)\n\tend',
                'if not blocked and otherKeyCooling() then\n\t\tblocked = true\n\tend',
            ):
                self.assertIn(needle,block,p)
            self.assertLess(block.index('restoredPrompt = prompt'),block.index('if restoredPrompt then'),p)
if __name__ == "__main__":
    unittest.main()
