"""Pass 57 round 14: GuidanceHud listens to Q_NpcHint changes and enqueues."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            for needle in (
                'player:GetAttributeChangedSignal("Q_NpcHint"):Connect(function()',
                'queueHintText(player:GetAttribute("Q_NpcHint"))',
                'table.insert(hintQueue, text)',
                'showNextHint()',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
