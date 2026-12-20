"""Pass 59 round 08: the held press is applied to the restored talk prompt when cooldown ends."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            self.assertIn('local function applyPendingTalkPress(prompt): boolean',s,p)
            a=s.index('local function applyPendingTalkPress(prompt): boolean')
            b=s.index('local function isTalkPrompt',a)
            block=s[a:b]
            for needle in (
                'if pendingTalkPressAt <= 0 then\n\t\treturn false\n\tend',
                'if os.clock() - pendingTalkPressAt > PENDING_TALK_PRESS_SECONDS then\n\t\t\tpendingTalkPressAt = 0\n\t\t\treturn false\n\t\tend',
                'if not prompt or prompt.Parent == nil or prompt.Enabled ~= true or not promptInRange(prompt) then',
                'pendingTalkPressAt = 0',
                'prompt:InputHoldBegin()\n\t\tprompt:InputHoldEnd()',
            ):
                self.assertIn(needle,block,p)
if __name__ == "__main__":
    unittest.main()
