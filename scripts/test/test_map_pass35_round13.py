"""Map audit pass 35 round 13 (combined world pass 16 remaining): TravelDoors buildDoor rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass35Round13(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function buildDoor(')
            block = s[a:s.index('local function safeTonumber(', a)]
            guard = 'if typeof(holder) ~= "Instance" or type(door) ~= "table" or type(door.key) ~= "string" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(yaw) ~= "number" or yaw ~= yaw or math.abs(yaw) == math.huge then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local model = holder:FindFirstChild("Door_" .. door.key)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
