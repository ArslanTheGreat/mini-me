"""Map audit pass 35 round 16 (combined world pass 16 remaining): TravelDoors finish rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass35Round16(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function finish(')
            block = s[a:s.index('local attempt', a)]
            guard = 'if typeof(player) ~= "Instance" or type(door) ~= "table" or type(reason) ~= "string" then\n\t\treturn\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('if token and tokens[player] ~= token then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
