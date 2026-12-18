"""Map audit pass 40 round 14: GirlGear.dropFromBank rejects non-string tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass40Round14(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function GirlGear.dropFromBank(player: Player, tier: string)'):s.index('-- a creature drops a helmet', s.index('function GirlGear.dropFromBank(player: Player, tier: string)'))]
            self.assertIn('if type(tier) ~= "string" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(tier) ~= "string" then\n\t\treturn nil\n\tend'), block.index('local grade = if tier == "vault"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
