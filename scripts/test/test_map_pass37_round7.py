"""Map audit pass 37 round 7: GirlGear.fit rejects bad player, girl id and socket."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GirlGear.luau"
M = ROOT / "projects/hidden-gems/Server/GirlGear.luau"


class MapPass37Round7(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false, "No player."\n\tend\n\tif type(girlId) ~= "string" then\n\t\treturn false, "No girl."\n\tend\n\tif not GirlGear.VALUE[socket] then\n\t\treturn false, "That socket does not exist."\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false, "No player."\n\tend\n\tif type(girlId) ~= "string" then\n\t\treturn false, "No girl."\n\tend\n\tif not GirlGear.VALUE[socket] then\n\t\treturn false, "That socket does not exist."\n\tend'), s.index('local girl = girlById(girlId)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
