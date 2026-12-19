"""Map audit pass 41 round 2: VaultDress pack stone upper row sits on the lower row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/VaultDress.luau"
M = ROOT / "projects/hidden-gems/Server/VaultDress.luau"


class MapPass41Round2(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('part("Pack stone", CFrame.new(cx + side * 26, floorY + 2.9, z + 1.5)', s, str(p))
            self.assertNotIn("floorY + 3.0, z + 1.5", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
