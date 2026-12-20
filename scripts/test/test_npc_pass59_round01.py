"""Pass 59 round 01: People declares the fair FIFO facing turn queue."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                '-- Pass 59 target 1: rotate the budget fairly.',
                'local facingTurnQueue = {}',
                'local facingTurnHead = 1',
                'local FACING_TURN_STALE_SECONDS = FACING_CHECK_INTERVAL * 4',
                'local function facingTurnDropStale(now: number)',
                'head.__facingQueued = false',
                'entry.__facingAskedAt = now',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
