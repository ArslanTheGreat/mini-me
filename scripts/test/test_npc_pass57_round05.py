"""Pass 57 round 05: TalkBox panelOpen includes the GirlCards collection and detail page."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'local function refreshTalkPrompts()',
                'local function holdTalkPrompt(prompt)',
                'local cards = playerGui:FindFirstChild("GirlCards")',
                'local page = cards:FindFirstChild("Collection", true)',
                'local detail = cards:FindFirstChild("Card detail", true)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
