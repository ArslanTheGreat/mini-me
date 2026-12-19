"""Pass 55 round 14: X close clears stale hold even when previous speaker is gone."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            self.assertIn("Pass 55 target 3: an X close drops every stale hold for this player at once.", s, p)
            a = s.index('if action == "closed" then')
            b = s.index("local previous = last[player]", a)
            self.assertIn("releaseStaleTalks(player, nil)", s[a:b], p)

if __name__ == "__main__":
    unittest.main()
