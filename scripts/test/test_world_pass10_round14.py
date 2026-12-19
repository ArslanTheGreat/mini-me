"""World pass 10 round 14: RusticFinish Finish.start is idempotent and resets its part counter.

Fresh fault: a second Finish.start rebuilt every dome cap, plant plate and climb brace on top of
the first pass and reported the running total of new parts instead of that pass's count.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticFinish.luau"


class T(unittest.TestCase):
    def test_start_runs_once_and_resets_added(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function Finish.start()"):]
            self.assertIn("if started then\n\t\treturn\n\tend", block, str(p))
            self.assertIn("started = true", block, str(p))
            self.assertIn("added = 0", block, str(p))
            self.assertLess(block.index("if started then"), block.index("local old = workspace:FindFirstChild(\"HG_RusticFinish\")"), str(p))
            self.assertLess(block.index("added = 0"), block.index("Finish.domes()"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
