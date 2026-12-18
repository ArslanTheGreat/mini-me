"""World pass 20 round 7: Clutter.crates guards cf, seed s and count n."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/Clutter.luau'
M = ROOT / 'projects/hidden-gems/Server/Clutter.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function crates(cf, s, n)"):s.index("local function boards(cf, s)")]
            self.assertIn('if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or type(n) ~= "number" or n ~= n or math.abs(n) == math.huge then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(cf) ~= "CFrame"'), body.index('for i = 1, n do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
