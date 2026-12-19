"""Pass 55 round 12: X close clears every stale hold before reading previous."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            a = s.index('if action == "closed" then')
            b = s.index("local previous = last[player]", a)
            self.assertIn("releaseStaleTalks(player, nil)", s[a:b], p)

if __name__ == "__main__":
    unittest.main()
