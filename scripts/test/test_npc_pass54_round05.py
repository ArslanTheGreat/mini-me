"""Pass 54 round 05: stale sweep skips the new speaker and checks player user id."""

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
            sec = s[a:b]
            self.assertIn("if model ~= keepModel then", sec, p)
            self.assertIn('local okUid, uid = pcall(function()', sec, p)
            self.assertIn("hadHold or (okUid and uid == player.UserId)", sec, p)

if __name__ == "__main__":
    unittest.main()
