"""Pass 59 round 06: TalkBox holds a second quick E press while the shared cooldown is active."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                '-- Pass 59 target 2: keep the second quick press on key or touch and apply it after the cooldown.',
                'local PENDING_TALK_PRESS_SECONDS = OTHER_KEY_COOLDOWN_SECONDS + 0.35',
                'local pendingTalkPressAt = 0',
                'local function rememberTalkPress(inputType, keyCode): boolean',
                'if not otherKeyCooling() then\n\t\t\treturn false\n\t\tend',
                'local isKey = keyCode == Enum.KeyCode.E',
                'pendingTalkPressAt = os.clock()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
