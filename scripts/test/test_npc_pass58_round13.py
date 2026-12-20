"""Pass 58 round 13: the shared E cooldown blocks the talk gate briefly after another prompt fires."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 3: hold talk prompts briefly after another E prompt fires',
                'local OTHER_KEY_COOLDOWN_SECONDS = 0.15',
                'local otherKeyTriggeredAt = 0',
                'local function otherKeyCooling(): boolean',
                'return otherKeyTriggeredAt > 0 and (os.clock() - otherKeyTriggeredAt) < OTHER_KEY_COOLDOWN_SECONDS',
                'if not blocked and otherKeyCooling() then\n\t\tblocked = true\n\tend',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
