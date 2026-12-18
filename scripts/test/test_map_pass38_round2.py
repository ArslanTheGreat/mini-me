"""Map audit pass 38 round 2: GirlGear.charge rejects bad player and girl id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass38Round2(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(girlId) ~= "string" then\n\t\treturn GirlGear.BASE_CHARGE\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(girlId) ~= "string" then\n\t\treturn GirlGear.BASE_CHARGE\n\tend'), s.rindex('return GirlGear.BASE_CHARGE + ((equipped.charm'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
