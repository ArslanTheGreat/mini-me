"""Map audit pass 36 round 16: GemkinGuidebook.priceOf rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinGuidebook.luau"


class MapPass36Round16(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Guidebook.priceOf(floor)')
            block = s[a:s.index('return if page then page.price else 0', a) + len('return if page then page.price else 0')]
            guard = 'if type(floor) ~= "number" or floor ~= floor or floor == math.huge or floor == -math.huge then\n\t\treturn 0\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local page = Guidebook.floors[floor]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
