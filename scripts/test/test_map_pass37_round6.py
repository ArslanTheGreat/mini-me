"""Map audit pass 37 round 6: GirlGear.dustPerHit guards bad numbers."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass37Round6(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(perSeam) ~= "number" or perSeam ~= perSeam or perSeam == math.huge or perSeam == -math.huge then\n\t\tperSeam = 0\n\tend\n\tif type(hits) ~= "number" or hits ~= hits or hits == math.huge or hits == -math.huge then\n\t\thits = 1\n\tend\n\treturn perSeam / math.max(1, hits)', s, str(p))
            self.assertLess(s.index('if type(perSeam) ~= "number" or perSeam ~= perSeam or perSeam == math.huge or perSeam == -math.huge then\n\t\tperSeam = 0\n\tend\n\tif type(hits) ~= "number" or hits ~= hits or hits == math.huge or hits == -math.huge then\n\t\thits = 1\n\tend\n\treturn perSeam / math.max(1, hits)'), s.index('return perSeam / math.max(1, hits)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
