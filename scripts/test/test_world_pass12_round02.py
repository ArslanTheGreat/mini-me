"""World pass 12 round 2: SeamWalk.next returns home for a non-finite start point.

Fresh fault: next() returned 0, 0, "hold", 0 when px or pz was NaN or infinite, teleporting a
body away from its home point instead of holding it at home like pullOut does.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


class T(unittest.TestCase):
    def test_next_non_finite_start_returns_home(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function SeamWalk.next("):s.index("-- The nearest clear point")]
            home = 'return hx, hz, "hold", SeamWalk.clearance(hx, hz, seams)'
            guard = "if finite(hx) and finite(hz) then"
            self.assertIn(guard, block, str(p))
            self.assertIn(home, block, str(p))
            self.assertIn('return 0, 0, "hold", 0', block, str(p))
            self.assertLess(block.index('if not finite(px) or not finite(pz) then'), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index(home), str(p))
            self.assertLess(block.index(home), block.index('return 0, 0, "hold", 0'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
