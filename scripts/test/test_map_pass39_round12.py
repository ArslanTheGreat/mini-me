"""Map audit pass 39 round 12: CuttingHouse.cut rejects a non-table core."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass39Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function CuttingHouse.cut(player)'):s.index('function CuttingHouse.build(solidGroundY)', s.index('function CuttingHouse.cut(player)'))]
            self.assertIn('if type(core) ~= "table" then\n\t\ttoast("This core cannot be cut yet")\n\t\treturn done(false, "no core")\n\tend', block, str(p))
            self.assertLess(block.index('if type(core) ~= "table" then\n\t\ttoast("This core cannot be cut yet")\n\t\treturn done(false, "no core")\n\tend'), block.index('local cutBonus = 0'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
