"""Pass 58 round 17: facingBlocked returns the cached result before it reaches workspace:Raycast."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            a=s.index('local function facingBlocked(entry, here: Vector3, nearest: Vector3): boolean')
            b=s.index('if ok then',a)
            block=s[a:b]
            self.assertIn('local lastAt = entry.__facingAt',block,p)
            self.assertIn('local lastBlocked = entry.__facingBlocked',block,p)
            self.assertIn('if type(lastAt) == "number" and type(lastBlocked) == "boolean" and now - lastAt < FACING_CHECK_INTERVAL then',block,p)
            self.assertIn('if lastTarget and (lastTarget - nearest).Magnitude < 0.75 then',block,p)
            self.assertIn('return lastBlocked',block,p)
            self.assertLess(block.index('return lastBlocked'),block.index('workspace:Raycast(from, dir, params)'),p)
            self.assertIn('entry.__facingAt = now',block,p)
            self.assertIn('entry.__facingBlocked = result',block,p)
            self.assertIn('entry.__facingTarget = nearest',block,p)
if __name__ == "__main__":
    unittest.main()
