"""Pass 55 round 09: TownFolk end-segment guard runs before the loopPath accept."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TownFolk"):
            s = H.text(p)
            self.assertIn("(dense[#dense] - dense[1]).Magnitude < 0.5", s, p)
            a = s.index("(dense[#dense] - dense[1]).Magnitude < 0.5")
            b = s.index("loopPath = dense", a)
            self.assertLess(a, b, p)
            self.assertIn("Pass 55 target 2", s, p)

if __name__ == "__main__":
    unittest.main()
