"""Pass 58 round 02: both Guidance terminal branches call clearHint, including the no-step branch."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            self.assertGreaterEqual(s.count('clearHint(player)'), 2, p)
            self.assertIn('\t\tsetIf(player, "Q_NpcDir", "")\n\t\tsetIf(player, "Q_NpcHint", "")\n\t\tclearHint(player)\n\t\tsetIf(player, "Q_NpcActive", false)',s,p)
            self.assertIn('hintToken[player] = (hintToken[player] or 0) + 1',s,p)
            self.assertIn('if hintToken[player] ~= token then',s,p)
if __name__ == "__main__":
    unittest.main()
