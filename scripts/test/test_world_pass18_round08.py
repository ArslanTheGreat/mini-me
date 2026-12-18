"""World pass 18 round 8: WorldPaint.luma rejects a non-Color3 value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/WorldPaint.luau'
M = ROOT / 'projects/hidden-gems/Server/WorldPaint.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function luma(c)"):s.index("-- Built work: the same family as the look pass")]
            self.assertIn('if typeof(c) ~= "Color3" then', body, str(p))
            self.assertIn('return 0', body, str(p))
            self.assertLess(body.index('typeof(c) ~= "Color3"'), body.index("0.2126 * c.R"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
