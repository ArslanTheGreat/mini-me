"""Pass 57 round 04: TalkBox drops destroyed deferred prompt without stuck state."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'heldTalkPrompts = {}',
                'prompt.Parent ~= nil',
                'prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
