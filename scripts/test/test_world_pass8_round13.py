"""World pass 8 round 13: FindGround.start must be idempotent and only lock the guard after a successful build."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"


class T(unittest.TestCase):
    def test_started_guard_wraps_the_build(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            cut = s.index("function Ground.start(")
            before, start = s[:cut], s[cut:]
            self.assertIn("local started = false", before, str(p))
            self.assertTrue(start.split("\n", 1)[1].startswith("\tif started then\n\t\treturn\n\tend"), str(p))
            self.assertIn("started = true", start, str(p))
            old = start.index('workspace:FindFirstChild("HG_FindGround")')
            self.assertLess(start.index("if started then"), old, str(p))
            self.assertLess(old, start.index("started = true"), str(p))
            self.assertLess(start.index("_ = IN"), start.index("started = true"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
