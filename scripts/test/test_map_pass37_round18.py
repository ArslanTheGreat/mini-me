"""Map audit pass 37 round 18: Doors.start skips a nil model from buildDoor."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass37Round18(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if not model then\n\t\t\tprint(string.format("[TravelDoors] skipped door %d: bad door data", index))\n\t\t\tcontinue\n\t\tend', s, str(p))
            self.assertLess(s.index('if not model then\n\t\t\tprint(string.format("[TravelDoors] skipped door %d: bad door data", index))\n\t\t\tcontinue\n\t\tend'), s.index('local prompt = nil'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
