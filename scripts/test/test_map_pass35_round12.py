"""Map audit pass 35 round 12 (combined world pass 16 remaining): TravelDoors piece rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass35Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function piece(')
            block = s[a:s.index('local function buildDoor(', a)]
            guard = 'if typeof(model) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(at) ~= "CFrame" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local found = model:FindFirstChild(name)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
