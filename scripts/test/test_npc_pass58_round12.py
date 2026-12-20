"""Pass 58 round 12: TalkBox watches PromptTriggered for a non-talk E prompt."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'promptService.PromptTriggered:Connect(function(prompt)',
                '-- Pass 58 target 3: one press fires one E prompt; the talk prompt comes back after.',
                'if sharesTalkKey(prompt) then',
                'otherKeyTriggeredAt = os.clock()',
                'refreshTalkPrompts()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
