"""Pass 56 round 02: aggregate hold expiry and chosen holder."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s=H.text(p)
            for needle in (
                'local function publishHolds(model): boolean',
                'model:SetAttribute("HG_TalkHold", maxExpiry)',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
