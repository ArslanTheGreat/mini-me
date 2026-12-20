"""Pass 58 round 19: when the ray budget is spent, facingBlocked returns the cached value or blocks."""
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
            for needle in (
                'if not takeFacingRayBudget(now) then\n\t\t\tif type(lastBlocked) == "boolean" then\n\t\t\t\treturn lastBlocked\n\t\t\tend\n\t\t\treturn true\n\t\tend',
            ):
                self.assertIn(needle,block,p)
            self.assertLess(block.index('if not takeFacingRayBudget(now) then'),block.index('local hit = workspace:Raycast(from, dir, params)'),p)
if __name__ == "__main__":
    unittest.main()
