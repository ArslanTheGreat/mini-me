"""Pass 56 round 13: giveWalkBack skips restore while riding."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s=H.text(p)
            for needle in (
                'local riding = ridingNow()',
                'if not riding and type(savedWalk) == "number"',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
