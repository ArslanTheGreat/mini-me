"""Pass 57 round 09: TalkBox and prompt gate copies match."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for name in ("TalkBox", "GuidanceHud", "People"):
            a,b=H.pair(name)
            self.assertEqual(H.text(a),H.text(b),name)
        for p in H.pair("TalkBox"):
            s=H.text(p)
            for needle in (
                '-- Pass 57 targets 1 and 2: gate NPC talk prompts',
                'local talkPromptGateBlocked = false',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
