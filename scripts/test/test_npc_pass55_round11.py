"""Pass 55 round 11: NpcTalk release sweep accepts a nil keepModel for all holds."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            self.assertIn("local function releaseStaleTalks(player: Player, keepModel: Instance?)", s, p)
            b = H.section(s, "local function releaseStaleTalks", "local function clickSpeak")
            self.assertIn("if player == nil then", b, p)
            self.assertNotIn("or keepModel == nil", b, p)

if __name__ == "__main__":
    unittest.main()
