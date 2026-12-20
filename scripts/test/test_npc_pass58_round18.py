"""Pass 58 round 18: the shared facing ray budget resets once per interval and decrements per ray."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            self.assertIn('local function takeFacingRayBudget(now: number): boolean',s,p)
            a=s.index('local function takeFacingRayBudget(now: number): boolean')
            b=s.index('local function facingBlocked',a)
            block=s[a:b]
            for needle in (
                'if type(now) ~= "number" or now ~= now then\n\t\treturn false',
                'if now - facingBudgetAt >= FACING_CHECK_INTERVAL then\n\t\tfacingBudgetAt = now\n\t\tfacingBudgetLeft = FACING_RAY_BUDGET',
                'if facingBudgetLeft <= 0 then\n\t\treturn false',
                'facingBudgetLeft -= 1\n\treturn true',
            ):
                self.assertIn(needle,block,p)
            self.assertIn('if not takeFacingRayBudget(now) then',s,p)
            self.assertLess(s.index('if not takeFacingRayBudget(now) then'),s.index('workspace:Raycast(from, dir, params)'),p)
if __name__ == "__main__":
    unittest.main()
