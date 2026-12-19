"""Map audit pass 42 round 01: Shapes.start hides every old ball even past the cap (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticShapes.luau"
M = ROOT / "projects/hidden-gems/Server/RusticShapes.luau"


class MapPass42Round01(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("if i > g.cap then", s, str(p))
            self.assertIn("if i <= g.cap then", s, str(p))
            self.assertIn("built += added - before\n\t\t\tend\n\t\t\td.Transparency = 1", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
