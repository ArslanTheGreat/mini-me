"""Pass 58 round 14: the watch loop refreshes each frame so the talk prompt returns after cooldown."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            a=s.index('local function watch()')
            block=s[a:a+500]
            self.assertIn('-- Pass 57 targets 1 and 2: run the prompt gate even while the talk box is closed.',block,p)
            self.assertIn('refreshTalkPrompts()',block,p)
            self.assertIn('local OTHER_KEY_COOLDOWN_SECONDS = 0.15',s,p)
            self.assertIn('if not blocked and otherKeyCooling() then',s,p)
if __name__ == "__main__":
    unittest.main()
