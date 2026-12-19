"""Pass 55 round 01: People resumes walkers when a player leaves."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("local function resumeWalkersAfterLeave(plr)", s, p)
            self.assertLess(s.index("resumeWalkersAfterLeave(plr)"), s.index("local function nearWalker"), p)
            self.assertIn("resumeWalkersAfterLeave(plr)", H.section(s, "Players.PlayerRemoving:Connect", "local function nearWalker"), p)

if __name__ == "__main__":
    unittest.main()
