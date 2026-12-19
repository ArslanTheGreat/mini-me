"""Pass 55 round 03: resume keeps a walker held by another player."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("local function resumeWalkersAfterLeave", s, p)
            b = H.section(s, "local function resumeWalkersAfterLeave", "local function nearWalker")
            for needle in ('GetAttribute("HG_TalkHold")', 'GetAttribute("HG_TalkUserId")', "uid ~= leavingId", "if not held then"):
                self.assertIn(needle, b, p)

if __name__ == "__main__":
    unittest.main()
