"""Map audit pass 40 round 13: GirlGear.dropFromSeam rejects non-string tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass40Round13(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function GirlGear.dropFromSeam(player: Player, tier: string)'):s.index("-- Marlow's rush core bank drops a charm", s.index('function GirlGear.dropFromSeam(player: Player, tier: string)'))]
            self.assertIn('if type(tier) ~= "string" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(tier) ~= "string" then\n\t\treturn nil\n\tend'), block.index('local rank = ({ timber = 1, village = 1, dark = 2, vault = 3 })[tier] or 1'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
