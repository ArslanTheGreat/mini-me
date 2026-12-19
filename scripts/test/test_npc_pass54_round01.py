"""Pass 54 round 01: NpcTalk sweep releases a stale hold for the same player."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            self.assertIn("local function releaseStaleTalks(player: Player, keepModel: Instance?)", s, p)
            self.assertLess(s.index("local function releaseStaleTalks"), s.index("local function clickSpeak"), p)

if __name__ == "__main__":
    unittest.main()
