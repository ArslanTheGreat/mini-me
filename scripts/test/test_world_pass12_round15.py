"""World pass 12 round 15: TravelDoors.sourceId rejects non-number, non-string values.

Fresh fault: sourceId called tonumber directly while the sibling safeTonumber checked the type
first, so a table or boolean teleport source value could error the arrival read.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_source_id_checks_type_before_tonumber(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function sourceId(value): number"):s.index("local function joinSource(")]
            guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
            self.assertIn(guard, block, str(p))
            self.assertIn("return 0", block, str(p))
            self.assertIn("local n = tonumber(value)", block, str(p))
            self.assertLess(block.index(guard), block.index("local n = tonumber(value)"), str(p))
            self.assertLess(block.index("return 0"), block.index("local n = tonumber(value)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
