"""Map audit pass 36 round 12: GemkinPools.areaOf rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass36Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Pools.areaOf(node)')
            block = s[a:s.index('local region = node:GetAttribute("Region")', a) + len('local region = node:GetAttribute("Region")')]
            guard = 'if typeof(node) ~= "Instance" then\n\t\treturn "road"\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local region = node:GetAttribute("Region")'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
