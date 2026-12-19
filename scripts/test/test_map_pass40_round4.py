"""Map audit pass 40 round 4: Pools.floorOf guards a node without GetPivot."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass40Round4(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Pools.floorOf(node)'):s.index('function Pools.find(', s.index('function Pools.floorOf(node)'))]
            self.assertIn('local okPivot, pivot = pcall(function()\n\t\treturn node:GetPivot()\n\tend)\n\tif not okPivot or typeof(pivot) ~= "CFrame" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('local okPivot, pivot = pcall(function()\n\t\treturn node:GetPivot()\n\tend)\n\tif not okPivot or typeof(pivot) ~= "CFrame" then\n\t\treturn nil\n\tend'), block.index('local p = pivot.Position'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
