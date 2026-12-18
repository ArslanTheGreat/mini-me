"""Map audit pass 38 round 8: Chibi.lighten guards bad colour and amount."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass38Round8(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(c) ~= "Color3" then\n\t\treturn c\n\tend\n\tif type(amount) ~= "number" or amount ~= amount or math.abs(amount) == math.huge then\n\t\tamount = 0\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(c) ~= "Color3" then\n\t\treturn c\n\tend\n\tif type(amount) ~= "number" or amount ~= amount or math.abs(amount) == math.huge then\n\t\tamount = 0\n\tend'), s.rindex('math.clamp(c.R + amount, 0, 1)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
