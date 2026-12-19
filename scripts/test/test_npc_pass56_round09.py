"""Pass 56 round 09: resume keeps stored waypoint index and alive guard."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            b=H.section(s,"local function resumeWalkersAfterLeave(plr)","local function nearWalker")
            for needle in (
                'if not walkerAlive(entry) then',
                'entry.humanoid:MoveTo(entry.waypoints[idx])',
            ):
                self.assertIn(needle, b, p)
if __name__ == "__main__":
    unittest.main()
