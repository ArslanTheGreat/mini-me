"""Pass 58 round 16: People declares the facing check interval and shared ray budget."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 4: cache each result and share a small ray budget',
                'local FACING_CHECK_INTERVAL = 0.25',
                'local FACING_RAY_BUDGET = 4',
                'local facingBudgetAt = -1e9',
                'local facingBudgetLeft = FACING_RAY_BUDGET',
                'local function takeFacingRayBudget(now: number): boolean',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
