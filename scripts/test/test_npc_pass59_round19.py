"""Pass 59 round 19: TalkBox resets held prompts, cooldown and pending press on death and respawn."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            self.assertIn('local function resetTalkPromptState()',s,p)
            a=s.index('local function resetTalkPromptState()')
            b=s.index('-- Pass 59 target 2: the same quick press',a)
            block=s[a:b]
            for needle in (
                'for prompt in pairs(heldTalkPrompts) do',
                'prompt.Enabled = true',
                'heldTalkPrompts = {}',
                'otherKeyPrompts = {}',
                'talkPromptGateBlocked = false',
                'otherKeyTriggeredAt = 0',
                'pendingTalkPressAt = 0',
            ):
                self.assertIn(needle,block,p)
            removing=s[s.index('player.CharacterRemoving:Connect(function()'):]
            self.assertIn('resetTalkPromptState()',removing[:removing.index('game:GetService("RunService").Heartbeat:Connect(watch)')],p)
            added=s.index('player.CharacterAdded:Connect(function()')
            self.assertIn('resetTalkPromptState()',s[added:added+160],p)
if __name__ == "__main__":
    unittest.main()
