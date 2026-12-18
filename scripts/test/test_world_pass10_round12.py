"""World pass 10 round 12: SeamRush.start is idempotent.

Fresh fault: every SeamRush.start call added another PlayerRemoving handler and another set of
three task.spawn loops, so a restart doubled publish, carry checks and rush openings.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_start_runs_once(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function SeamRush.start("):s.index("function SeamRush.start(") + 400]
            self.assertIn("if started then", block, str(p))
            self.assertIn("started = true", block, str(p))
            self.assertLess(block.index("if started then"), block.index("Players.PlayerRemoving:Connect"), str(p))
            self.assertLess(block.index("if started then"), block.index("task.spawn"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
