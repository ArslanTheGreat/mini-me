"""World pass 12 round 18: RusticLook.repaint resets its skipped and pale counters.

Fresh fault: repaint() reset repainted and matched but not skipped or pale, so a second repaint
carried the previous counts and printed a running total.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


class T(unittest.TestCase):
    def test_repaint_resets_all_four_counters(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Look.repaint()"):]
            want = "stats.repainted, stats.matched, stats.skipped, stats.pale = 0, 0, 0, 0"
            self.assertIn(want, block, str(p))
            self.assertNotIn("stats.repainted, stats.matched = 0, 0", block, str(p))
            self.assertLess(block.index(want), block.index("for _, g in ipairs(town:GetChildren()) do"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
