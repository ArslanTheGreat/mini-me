"""Map audit pass 39 round 13: CuttingHouse.rateFor normalises bad seam glimmer."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass39Round13(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function CuttingHouse.rateFor(core, gradeBonus)'):s.index('-- Cut one core.', s.index('function CuttingHouse.rateFor(core, gradeBonus)'))]
            self.assertIn('if type(glimmer) ~= "number" or glimmer ~= glimmer or glimmer == math.huge or glimmer == -math.huge or glimmer < 0 then\n\t\t\tglimmer = 0\n\t\telse\n\t\t\tglimmer = math.floor(glimmer)\n\t\tend', block, str(p))
            self.assertLess(block.index('if type(glimmer) ~= "number" or glimmer ~= glimmer or glimmer == math.huge or glimmer == -math.huge or glimmer < 0 then\n\t\t\tglimmer = 0\n\t\telse\n\t\t\tglimmer = math.floor(glimmer)\n\t\tend'), block.index('return shards, glimmer'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
