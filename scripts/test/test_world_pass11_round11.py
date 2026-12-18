"""World pass 11 round 11: RusticLook.start is idempotent and runs once.

Fresh fault: Look.start had no started flag, so a second call repainted, re-lit, rebuilt props and
clutter and started a second flicker loop on the same world.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


class T(unittest.TestCase):
    def test_look_start_runs_once(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function Look.start()"):]
            guard = "if started then\n\t\treturn\n\tend"
            self.assertIn(guard, block, str(p))
            start = block.index(guard)
            self.assertLess(start, block.index("pcall(Look.LocalAtmosphere)"), str(p))
            self.assertIn("started = true", block, str(p))
            self.assertGreater(block.index("started = true"), block.index("Look.flickerStart()"), str(p))
            self.assertLess(block.index("started = true"), block.index("[Look] done:"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
