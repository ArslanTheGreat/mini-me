"""World pass 22 round 16: TravelDoors.buildDoor guards door.here before indexing it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/TravelDoors.luau'
M = ROOT / 'projects/hidden-gems/Server/TravelDoors.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function buildDoor(")
            body = s[a:s.index("local function safeTonumber(", a)]
            self.assertIn('if typeof(door.here) ~= "Vector3"', body, str(p))
            self.assertIn("math.abs(door.here.Z) == math.huge then", body, str(p))
            self.assertLess(body.index('if typeof(door.here) ~= "Vector3"'), body.index("local ground = groundAt(door.here.X"), str(p))
            self.assertLess(body.index("math.abs(door.here.Z) == math.huge then"), body.index("local ground = groundAt(door.here.X"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
