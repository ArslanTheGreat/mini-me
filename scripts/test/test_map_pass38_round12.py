"""Map audit pass 38 round 12: finish rejects bad door name or place key."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass38Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then\n\t\treturn\n\tend', s, str(p))
            self.assertLess(s.index('if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then\n\t\treturn\n\tend'), s.rindex('player:SetAttribute("BETA_TravelState", "refused")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
