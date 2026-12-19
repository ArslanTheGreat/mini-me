"""Map audit pass 40 round 18: GemkinGuidebook guards non-table GemkinPools.rows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinGuidebook.luau"


class MapPass40Round18(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local FREE = {}'):s.index('table.sort(Guidebook.floorOrder)')]
            self.assertIn('local rows = if type(GemkinPools.rows) == "table" then GemkinPools.rows else {}\nfor _, row in ipairs(rows) do', block, str(p))
            self.assertLess(block.index('local rows = if type(GemkinPools.rows) == "table" then GemkinPools.rows else {}'), block.index('for _, row in ipairs(rows) do'), str(p))
            self.assertLess(block.index('for _, row in ipairs(rows) do'), block.index('local page = pageFor(row.floor)'), str(p))
            self.assertNotIn("for _, row in ipairs(GemkinPools.rows) do", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
