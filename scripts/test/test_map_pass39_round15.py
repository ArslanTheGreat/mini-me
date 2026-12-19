"""Map audit pass 39 round 15: Pools.find rejects non-finite floor or tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass39Round15(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Pools.find(floor, kind, tier, map, zone)'):s.index('-- the row an ore node reads', s.index('function Pools.find(floor, kind, tier, map, zone)'))]
            self.assertIn('if floor ~= floor or math.abs(floor) == math.huge or tier ~= tier or math.abs(tier) == math.huge then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if floor ~= floor or math.abs(floor) == math.huge or tier ~= tier or math.abs(tier) == math.huge then\n\t\treturn nil\n\tend'), block.index('local m = map or "*"'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
