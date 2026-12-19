"""World pass 12 round 14: SeamRush.openNow rejects an unknown or non-string forced tier.

Fresh fault: openNow trusted forcedTier, so "bogus" or a number built a vein with no known name
and lookup tables fell through to fallbacks instead of picking a real tier.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_open_now_validates_forced_tier(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function SeamRush.openNow("):]
            guard = 'if type(tierId) ~= "string" or not SeamRush.NAMES[tierId] then\n\t\ttierId = nil\n\tend'
            self.assertIn("local tierId = forcedTier", block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertIn("if not tierId then", block, str(p))
            self.assertLess(block.index("local tierId = forcedTier"), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index("if not tierId then"), str(p))
            self.assertLess(block.index("if not tierId then"), block.index("local spot = freeSpot"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
