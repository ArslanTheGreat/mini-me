"""Pass 57 round 03: TalkBox restores deferred talk prompt after page closes."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'if next(heldTalkPrompts) ~= nil then',
                'prompt:IsDescendantOf(workspace)',
                'prompt.Enabled = true',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
