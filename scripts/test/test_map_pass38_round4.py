"""Map audit pass 38 round 4: GirlGear.state rejects bad player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass38Round4(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn { girls = {} }\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn { girls = {} }\n\tend'), s.rindex('local DeepWell = Deep()'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
