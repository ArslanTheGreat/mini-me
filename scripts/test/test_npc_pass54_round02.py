"""Pass 54 round 02: click talk closes any old speaker hold before opening."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            self.assertIn("local function releaseStaleTalks", s, p)
            a = s.index("local function releaseStaleTalks")
            b = s.index("local function clickSpeak", a)
            c = s.index("last[player] = { who = model, at = now }", b)
            sec = s[b:c]
            self.assertIn("releaseStaleTalks(player, model)", sec, p)

if __name__ == "__main__":
    unittest.main()
