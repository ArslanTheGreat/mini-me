"""Pass 58 round 06: an empty Q_NpcHint clear reaches clearHints instead of being ignored."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            for needle in (
                'if type(text) ~= "string" then\n\t\treturn\n\tend',
                'if text == "" then\n\t\tclearHints()\n\t\treturn\n\tend',
                'player:GetAttributeChangedSignal("Q_NpcHint"):Connect(function()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
