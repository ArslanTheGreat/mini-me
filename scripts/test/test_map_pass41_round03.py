"""Map audit pass 41 round 3: VaultDress lantern top meets the lantern hook."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/VaultDress.luau"
M = ROOT / "projects/hidden-gems/Server/VaultDress.luau"


class MapPass41Round3(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('local lantern = part("Vault lantern", CFrame.new(cx - 22, floorY + 4.8, cz - 2)', s, str(p))
            self.assertNotIn("CFrame.new(cx - 22, floorY + 4.6, cz - 2)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
