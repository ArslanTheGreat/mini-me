"""Pass 59 round 02: facingTurnAdmit enqueues a waiting NPC once and admits only the queue head."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            self.assertIn('local function facingTurnAdmit(entry, now: number): boolean',s,p)
            a=s.index('local function facingTurnAdmit(entry, now: number): boolean')
            b=s.index('local function facingTurnFinish',a)
            block=s[a:b]
            for needle in (
                'if entry == nil then\n\t\treturn true\n\tend',
                'facingTurnDropStale(now)',
                'entry.__facingAskedAt = now',
                'if entry.__facingQueued ~= true then\n\t\tentry.__facingQueued = true\n\t\ttable.insert(facingTurnQueue, entry)\n\tend',
                'return facingTurnQueue[facingTurnHead] == entry',
            ):
                self.assertIn(needle,block,p)
if __name__ == "__main__":
    unittest.main()
