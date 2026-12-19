"""World pass 13 round 2: SeamWalk.pullOut falls back to 0, 0, 0 when home is non-finite.

Fresh fault: pullOut returned hx, hz for a non-number or non-finite start point without checking
that the home point was finite, so a NaN home still came back as NaN.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


class T(unittest.TestCase):
    def test_pullout_requires_finite_home(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            pull = s[s.index("function SeamWalk.pullOut("):]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" then', pull, str(p))
            home = "if finite(hx) and finite(hz) then"
            self.assertEqual(pull.count(home), 2, str(p))
            self.assertEqual(pull.count("return 0, 0, 0"), 2, str(p))
            self.assertLess(pull.index('if type(x) ~= "number" or type(z) ~= "number" then'), pull.index(home), str(p))
            self.assertLess(pull.index(home), pull.index("for ring = 1, 12 do"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
