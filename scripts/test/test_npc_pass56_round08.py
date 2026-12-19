"""Pass 56 round 08: resume removes unloaded walker before any MoveTo."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            b=H.section(s,"local function resumeWalkersAfterLeave(plr)","local function nearWalker")
            for needle in (
                'for i = #tracked, 1, -1 do',
                'table.remove(tracked, i)',
                'if not walkerAlive(entry) then',
            ):
                self.assertIn(needle, b, p)
if __name__ == "__main__":
    unittest.main()
