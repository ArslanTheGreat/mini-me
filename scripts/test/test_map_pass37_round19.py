"""Map audit pass 37 round 19: TeleportInitFailed handler rejects non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass37Round19(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) ~= "Instance" then\n\t\t\treturn\n\t\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) ~= "Instance" then\n\t\t\treturn\n\t\tend'), s.index('local text = string.format("result=%s placeId=%s message=%s"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
