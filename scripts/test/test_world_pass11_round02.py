"""World pass 11 round 2: Landing.heightFor rejects non-finite speed before math.abs.

Fresh fault: heightFor passed a non-number straight to math.abs and turned infinite speed into
infinite height, while classify and damage already rejected non-finite speed.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "Landing.luau"


class T(unittest.TestCase):
    def test_height_for_rejects_non_finite_speed(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            h = s[s.index("function Landing.heightFor("):s.index("-- ---------------------------------------------------------------- the place side")]
            self.assertIn("if not finite(speedDown) then\n\t\treturn 0\n\tend", h, str(p))
            self.assertLess(h.index("if not finite(speedDown) then"), h.index("math.abs(speedDown)"), str(p))
            self.assertNotIn("math.abs(speedDown or 0)", h, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
