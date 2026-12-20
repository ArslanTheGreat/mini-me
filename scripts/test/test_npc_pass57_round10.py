"""Pass 57 round 10: Guidance server queue shows first hint now."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                'local HINT_GAP_SECONDS = 3',
                'local function flushHint(player: Player)',
                'setIf(player, "Q_NpcHint", text)',
                'queueHint(player, npcHintFor(npcSpec, npcInfo))',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
