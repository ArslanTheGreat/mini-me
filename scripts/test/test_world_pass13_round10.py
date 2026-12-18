"""World pass 13 round 10: GuidePanel.validFloor checks the value type before tonumber.

Fresh fault: validFloor called tonumber(value) directly, so a table or boolean floor argument
could error before the unknown-floor check ran.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


class T(unittest.TestCase):
    def test_valid_floor_guards_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function validFloor(value): number?"):s.index("openPanel = function(floor)")]
            guard = 'if type(value) ~= "number" and type(value) ~= "string" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn("local n = tonumber(value)", block, str(p))
            self.assertLess(block.index(guard), block.index("local n = tonumber(value)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
