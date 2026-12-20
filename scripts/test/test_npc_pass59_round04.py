"""Pass 59 round 04: facingBlocked defers non-head NPCs and serves the head before the ray."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            a=s.index('local function facingBlocked(entry, here: Vector3, nearest: Vector3): boolean')
            b=s.index('if ok then',a)
            block=s[a:b]
            for needle in (
                'if not facingTurnAdmit(entry, now) then\n\t\t\tif type(lastBlocked) == "boolean" then\n\t\t\t\treturn lastBlocked\n\t\t\tend\n\t\t\treturn true\n\t\tend',
                'if not takeFacingRayBudget(now) then',
                'facingTurnFinish(entry)\n\t\tlocal params = RaycastParams.new()',
            ):
                self.assertIn(needle,block,p)
            self.assertLess(block.index('if not facingTurnAdmit(entry, now) then'),block.index('if not takeFacingRayBudget(now) then'),p)
            self.assertLess(block.index('facingTurnFinish(entry)'),block.index('workspace:Raycast(from, dir, params)'),p)
if __name__ == "__main__":
    unittest.main()
