"""Map audit pass 39 round 14: Pools.keyFor normalises non-string map/kind/zone."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass39Round14(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Pools.keyFor(map, floor, kind, tier, zone)'):s.index('Pools.rows = {}', s.index('function Pools.keyFor(map, floor, kind, tier, zone)'))]
            self.assertIn('if type(map) ~= "string" then\n\t\tmap = "*"\n\tend\n\tif type(kind) ~= "string" then\n\t\tkind = ""\n\tend\n\tif type(zone) ~= "string" then\n\t\tzone = "*"\n\tend', block, str(p))
            self.assertLess(block.index('if type(map) ~= "string" then\n\t\tmap = "*"\n\tend\n\tif type(kind) ~= "string" then\n\t\tkind = ""\n\tend\n\tif type(zone) ~= "string" then\n\t\tzone = "*"\n\tend'), block.index('return string.format("%s|%d|%s|%d|%s", map or "*", floor, kind, tier, zone or "*")'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
