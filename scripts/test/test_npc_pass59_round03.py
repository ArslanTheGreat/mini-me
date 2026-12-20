"""Pass 59 round 03: facingTurnFinish pops only the served head and resets an empty queue."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            self.assertIn('local function facingTurnFinish(entry)',s,p)
            a=s.index('local function facingTurnFinish(entry)')
            b=s.index('local function facingBlocked',a)
            block=s[a:b]
            for needle in (
                'if facingTurnQueue[facingTurnHead] == entry then',
                'facingTurnQueue[facingTurnHead] = nil',
                'facingTurnHead += 1',
                'entry.__facingQueued = false',
                'if facingTurnHead > #facingTurnQueue then\n\t\t\tfacingTurnQueue = {}\n\t\t\tfacingTurnHead = 1',
            ):
                self.assertIn(needle,block,p)
if __name__ == "__main__":
    unittest.main()
