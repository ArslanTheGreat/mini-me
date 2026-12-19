"""Map audit pass 40 round 15: GirlGear.dropFromCreature rejects non-string kind."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass40Round15(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function GirlGear.dropFromCreature(player: Player, kind: string)'):s.index('-- ---------------------------------------------------------------- the look', s.index('function GirlGear.dropFromCreature(player: Player, kind: string)'))]
            self.assertIn('if type(kind) ~= "string" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(kind) ~= "string" then\n\t\treturn nil\n\tend'), block.index('local grade = if kind == "worm"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
