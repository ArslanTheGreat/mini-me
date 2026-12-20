"""Pass 58 round 10: promptInRange drops cleanly when the player has no root or bad distance."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            self.assertIn('local function promptInRange(prompt): boolean',s,p)
            a=s.index('local function promptInRange(prompt): boolean')
            b=s.index('local function refreshTalkPrompts()',a)
            block=s[a:b]
            for needle in (
                'if not prompt or typeof(prompt) ~= "Instance" or prompt.Parent == nil then\n\t\t\treturn false',
                'if not (root and root:IsA("BasePart")) then\n\t\t\treturn false',
                'if not pos then\n\t\t\treturn false',
                'return ok and inRange == true',
            ):
                self.assertIn(needle,block,p)
if __name__ == "__main__":
    unittest.main()
