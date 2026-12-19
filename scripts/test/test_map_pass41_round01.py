"""Map audit pass 41 round 1: VaultDress.part has one argument guard and no stray return."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/VaultDress.luau"
M = ROOT / "projects/hidden-gems/Server/VaultDress.luau"


class MapPass41Round1(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function part(name, cf, size, colour, material, collide)"):s.index("local function seeded", s.index("local function part(name, cf, size, colour, material, collide)"))]
            self.assertIn('if typeof(folder) ~= "Instance" then\n\t\treturn nil\n\tend\n\tlocal p = Instance.new("Part")', block, str(p))
            self.assertEqual(block.count("return nil"), 2, str(p))
            self.assertNotIn('\t\treturn nil\n\tend\n\t\treturn nil\n\tend', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
