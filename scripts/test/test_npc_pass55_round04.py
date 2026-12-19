"""Pass 55 round 04: resume sends the walker back to its loop waypoint once."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("local function resumeWalkersAfterLeave", s, p)
            b = H.section(s, "local function resumeWalkersAfterLeave", "local function nearWalker")
            self.assertIn("entry.humanoid:MoveTo(entry.waypoints[idx])", b, p)
            self.assertIn("idx > #entry.waypoints", b, p)
            self.assertEqual(1, b.count("MoveTo(entry.waypoints[idx])"), p)

if __name__ == "__main__":
    unittest.main()
