"""Map audit pass 38 round 1: GirlGear.health rejects bad player and girl id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass38Round1(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(girlId) ~= "string" then\n\t\treturn GirlGear.BASE_HEALTH\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(girlId) ~= "string" then\n\t\treturn GirlGear.BASE_HEALTH\n\tend'), s.rindex('return GirlGear.BASE_HEALTH + ((equipped.head'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
