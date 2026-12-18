"""HudClient.read guards value type before tonumber.

Fresh fault: read passed any attribute or leaderstat value to tonumber, so a boolean or table value errored the whole HUD refresh.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/HudClient.luau'
M = ROOT / 'projects/hidden-gems/Client/HudClient.luau'


class T(unittest.TestCase):
    def test_read_guards_value_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function read('):s.index('local function compact')]
            self.assertIn('local number = if type(v) == "number" or type(v) == "string" then tonumber(v) else nil', block, str(p))
            self.assertLess(block.index('local number = if type(v) == "number"'), block.index('if type(number) == "number"'), str(p))
            self.assertNotIn('local number = tonumber(v)', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
