"""Pass 55 round 07: turn point keeps rest, MoveTo next waypoint and counters reset."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("Pass 55 target 2: the turn point resumes in the walk pose", s, p)
            b = H.section(s, "if (entry.rest or 0) > 0 then", "local target = entry.waypoints[entry.index]")
            for needle in ("entry.humanoid:MoveTo(entry.waypoints[entry.index])", "entry.stuckFor = 0", "entry.nudges = 0", "entry.stuckCycles = 0", "entry.rest = nil"):
                self.assertIn(needle, b, p)

if __name__ == "__main__":
    unittest.main()
