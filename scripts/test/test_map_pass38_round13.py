"""Map audit pass 38 round 13: Pools.keyFor normalises non-number floor and tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass38Round13(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(floor) ~= "number" or floor ~= floor or math.abs(floor) == math.huge then\n\t\tfloor = 0\n\tend\n\tif type(tier) ~= "number" or tier ~= tier or math.abs(tier) == math.huge then\n\t\ttier = 0\n\tend', s, str(p))
            self.assertLess(s.index('if type(floor) ~= "number" or floor ~= floor or math.abs(floor) == math.huge then\n\t\tfloor = 0\n\tend\n\tif type(tier) ~= "number" or tier ~= tier or math.abs(tier) == math.huge then\n\t\ttier = 0\n\tend'), s.rindex('return string.format("%s|%d|%s|%d|%s"'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
