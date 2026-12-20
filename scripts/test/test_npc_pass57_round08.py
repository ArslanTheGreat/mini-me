"""Pass 57 round 08: TalkBox scan holds all talk prompt names and avoids duplicates."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'name == "HG_TalkPrompt" or name == "TalkPrompt"',
                'if prompt.Enabled == true then',
                'heldTalkPrompts[prompt] = true',
                'for _, item in ipairs(items) do',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
