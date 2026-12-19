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
            term = 'exp' if 'expPerSeamCut' in block else 'glimmer'
            guard = 'if type(' + term + ') ~= "number" or ' + term + ' ~= ' + term + ' or ' + term + ' == math.huge or ' + term + ' == -math.huge or ' + term + ' < 0 then\n\t\t\t' + term + ' = 0\n\t\telse\n\t\t\t' + term + ' = math.floor(' + term + ')\n\t\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('return shards, ' + term), str(p))
        # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
