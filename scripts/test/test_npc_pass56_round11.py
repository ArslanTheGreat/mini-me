"""Pass 56 round 11: ride signals read HG_Riding, HG_Ride and seat."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s=H.text(p)
            for needle in (
                'local function ridingNow(): boolean',
                'player:GetAttribute("HG_Riding") == true',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
