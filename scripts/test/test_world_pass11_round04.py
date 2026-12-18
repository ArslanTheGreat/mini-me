"""World pass 11 round 4: RusticFinish Finish.start marks started only after the build succeeds.

Fresh fault: started was set before the folder, domes, sweep and climb ran, so an error during the
build left started true and a retry did nothing.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticFinish.luau"


class T(unittest.TestCase):
    def test_started_marked_after_climb(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Finish.start()"):]
            self.assertIn("if started then\n\t\treturn\n\tend", block, str(p))
            self.assertIn("started = true", block, str(p))
            self.assertLess(block.index("added = 0"), block.index("Finish.domes()"), str(p))
            self.assertGreater(block.index("started = true"), block.index("Finish.climb()"), str(p))
            self.assertLess(block.index("started = true"), block.index("[Finish] done:"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
