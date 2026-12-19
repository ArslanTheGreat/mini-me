"""World pass 11 round 1: SeamWalk.pullOut returns home for a non-finite start point.

Fresh fault: the combined finite guard at the top of pullOut caught a NaN or infinite x/z and
returned x, z, 0 before the later home-point branch, so a non-finite position still came back
NaN instead of the body home.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


class T(unittest.TestCase):
    def test_non_finite_start_returns_home_before_combined_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            pull = s[s.index("function SeamWalk.pullOut("):]
            home = "if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then"
            self.assertIn(home, pull, str(p))
            self.assertIn("return hx, hz, SeamWalk.clearance(hx, hz, seams)", pull, str(p))
            self.assertIn("if not finite(x) or not finite(z) or not finite(hx) or not finite(hz) or not finite(range) or range <= 0 then", pull, str(p))
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" then', pull, str(p))
            self.assertLess(pull.index('if type(x) ~= "number" or type(z) ~= "number" then'), pull.index("for ring = 1, 12 do"), str(p))
            self.assertLess(pull.index(home), pull.index("if not finite(x) or not finite(z) or not finite(hx)"), str(p))
            self.assertLess(pull.index("return hx, hz, SeamWalk.clearance(hx, hz, seams)"), pull.index("for ring = 1, 12 do"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
