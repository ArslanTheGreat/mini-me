"""Pass 57 round 06: TalkBox tracks another prompt that wants the same E key."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'local otherKeyPrompts = {}',
                'local function sharesTalkKey(prompt): boolean',
                'prompt.KeyboardKeyCode == Enum.KeyCode.E',
                'otherKeyPrompts[prompt] = true',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
