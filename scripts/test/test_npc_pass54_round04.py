"""Pass 54 round 04: stale sweep clears hold, user and old line."""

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
            for needle in ('model:SetAttribute("HG_TalkHold", nil)', 'model:SetAttribute("HG_TalkUserId", nil)', 'said.Value = ""'):
                self.assertIn(needle, sec, p)

if __name__ == "__main__":
    unittest.main()
