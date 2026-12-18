"""Map audit pass 35 round 15 (combined world pass 16 remaining): TravelDoors placeOnArrival rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass35Round15(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function placeOnArrival(')
            block = s[a:s.index('local function watchArrival(', a)]
            guard = 'if typeof(player) ~= "Instance" then\n\t\treturn false\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn('if typeof(char) ~= "Instance" or type(layout) ~= "table" then\n\t\treturn false\n\tend', block, str(p))
            self.assertLess(block.index(guard), block.index('local root = char:FindFirstChild("HumanoidRootPart")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
