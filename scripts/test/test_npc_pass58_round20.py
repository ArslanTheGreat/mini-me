"""Pass 58 round 20: all BETA/map copies match and TownFolk keeps the People facing path."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for kind in ("TalkBox", "Guidance", "GuidanceHud", "People", "TownFolk"):
            a,b=H.pair(kind)
            self.assertEqual(H.text(a),H.text(b),kind)
        for p in H.pair('TownFolk'):
            self.assertIn('People.walkLoop',H.text(p),p)
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                'not facingBlocked(entry, here, nearest)',
                'local FACING_CHECK_INTERVAL = 0.25',
                'local FACING_RAY_BUDGET = 4',
                'if not takeFacingRayBudget(now) then',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
