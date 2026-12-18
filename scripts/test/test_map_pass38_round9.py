"""Map audit pass 38 round 9: Save.push rejects bad player before writing attributes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Save.luau"
M = ROOT / "projects/hidden-gems/Server/Save.luau"


class MapPass38Round9(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend'), s.rindex('pushProfile(player, Save.profile(player))'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
