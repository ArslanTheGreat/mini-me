"""World pass 22 round 15: TravelDoors.piece rejects non-finite size and CFrame."""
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
            a = s.index("local function piece(")
            body = s[a:s.index("local function buildDoor(", a)]
            self.assertIn("size.X ~= size.X", body, str(p))
            self.assertIn("math.abs(at.Z) == math.huge", body, str(p))
            self.assertLess(body.index("size.X ~= size.X"), body.index('Instance.new("Part")'), str(p))
            self.assertLess(body.index("math.abs(at.Z) == math.huge"), body.index('local found = model:FindFirstChild(name)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
