"""Pass 56 round 15: ride-safe hint pair stays identical and Guidance counts a talk once."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s=H.text(p)
            self.assertIn("Pass 56 target 3", s, p)
            self.assertIn("if hum and not riding then", s, p)
        for p in H.pair("Guidance"):
            s=H.text(p)
            self.assertIn("s.talked[key] ~= true", s, p)
            self.assertIn("s.talked[key] = true", s, p)
            b=H.section(s,"function Guidance.talkDone","function Guidance.accept")
            for bad in ("WalkSpeed","Humanoid","Sit","HG_Riding"):
                self.assertNotIn(bad,b,p)
if __name__ == "__main__":
    unittest.main()
