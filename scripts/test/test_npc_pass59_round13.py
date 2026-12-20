"""Pass 59 round 13: Guidance.start watches zone attributes for new and existing players."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                'record(player)\n\t\t\tpublish(player)\n\t\t\twatchHintZone(player)\n\t\t\tsetPrompts()',
                'for _, player in ipairs(Players:GetPlayers()) do\n\t\trecord(player)\n\t\tpublish(player)\n\t\twatchHintZone(player)\n\tend',
            ):
                self.assertIn(needle,s,p)
            self.assertGreaterEqual(s.count('watchHintZone(player)'),2,p)
if __name__ == "__main__":
    unittest.main()
