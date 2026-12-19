"""Pass 55 round 02: resume clears paused, pause, rest and stuck counters."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("local function resumeWalkersAfterLeave", s, p)
            b = H.section(s, "local function resumeWalkersAfterLeave", "local function nearWalker")
            for needle in ("entry.paused = false", "entry.pause = nil", "entry.rest = nil", "entry.stuckFor = 0", "entry.nudges = 0", "entry.stuckCycles = 0", "entry.moving = true"):
                self.assertIn(needle, b, p)

if __name__ == "__main__":
    unittest.main()
