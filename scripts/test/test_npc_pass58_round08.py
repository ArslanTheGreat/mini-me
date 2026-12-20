"""Pass 58 round 08: TalkBox promptInRange measures player root against the prompt parent."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 2: a held prompt only comes back when the player is still in range.',
                'local PROMPT_RANGE_MARGIN = 0.75',
                'local function promptInRange(prompt): boolean',
                'local maxDist = prompt.MaxActivationDistance',
                'local root = ch and ch:FindFirstChild("HumanoidRootPart")',
                'if parent and parent:IsA("BasePart") then',
                'elseif parent and parent:IsA("Attachment") then',
                'return d == d and d <= maxDist + PROMPT_RANGE_MARGIN',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
