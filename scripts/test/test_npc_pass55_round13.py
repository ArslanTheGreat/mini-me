"""Pass 55 round 13: leave and respawn clear every stale hold for the player."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            b = H.section(s, "local function resetPlayerTalk(player)", "local function closeLostSpeakers")
            self.assertIn("releaseStaleTalks(player, nil)", b, p)
            self.assertLess(b.index("releaseStaleTalks(player, nil)"), b.index("last[player] = nil"), p)

if __name__ == "__main__":
    unittest.main()
