"""Pass 58 round 11: a held prompt is restored at most once and only while still in range."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            a=s.index('if next(heldTalkPrompts) ~= nil then')
            b=s.index('local okPromptService',a)
            block=s[a:b]
            self.assertIn('heldTalkPrompts = {}',block,p)
            self.assertLess(block.index('heldTalkPrompts = {}'),block.index('for _, prompt in ipairs(restore)'),p)
            self.assertIn('if okAlive and alive and promptInRange(prompt) then',block,p)
            self.assertEqual(block.count('prompt.Enabled = true'),1,p)
if __name__ == "__main__":
    unittest.main()
