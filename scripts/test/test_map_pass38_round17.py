"""Map audit pass 38 round 17: DayCycle.colourClose rejects non-Color3 input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau"
M = ROOT / "projects/hidden-gems/Server/DayCycle.luau"


class MapPass38Round17(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then\n\t\treturn false\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then\n\t\treturn false\n\tend'), s.rindex('local t = tol or 0.01'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
