"""World pass 12 round 17: Claim.collect rejects a non-finite pending amount.

Fresh fault: collect() tested plot.pending < 0.5, so a NaN pending passed the test and errored
math.floor, and an infinite pending paid an infinite amount.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


class T(unittest.TestCase):
    def test_collect_requires_finite_pending(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Claim.collect("):]
            guard = 'if type(plot.pending) ~= "number" or plot.pending ~= plot.pending or plot.pending == math.huge or plot.pending == -math.huge or plot.pending < 0.5 then'
            self.assertIn(guard, block, str(p))
            self.assertNotIn("if not plot.pending or plot.pending < 0.5 then", block, str(p))
            self.assertLess(block.index(guard), block.index("local amount = math.floor(plot.pending)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
