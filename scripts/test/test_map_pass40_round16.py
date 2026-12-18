"""Map audit pass 40 round 16: CuttingHouse.rateFor rejects a non-table rate row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass40Round16(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function CuttingHouse.rateFor(core, gradeBonus)'):s.index('-- Cut one core.', s.index('function CuttingHouse.rateFor(core, gradeBonus)'))]
            self.assertIn('if type(row) ~= "table" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(row) ~= "table" then\n\t\treturn nil\n\tend'), block.index('local shards = row[CuttingHouse.gradeNameFor(core, gradeBonus)]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
