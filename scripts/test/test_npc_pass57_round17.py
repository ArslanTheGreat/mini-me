"""Pass 57 round 17: People turnBody skips look-at through a wall or stall and falls back to home."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                'and math.abs(nearest.Y - here.Y) <= 3.5 and not facingBlocked(entry, here, nearest) then',
                'elseif entry.home then',
                'target = CFrame.lookAt(here, here + look)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
