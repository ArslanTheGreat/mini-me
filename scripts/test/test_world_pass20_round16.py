"""World pass 20 round 16: Clutter.carvedSign guards cf."""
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
            body = s[s.index("local function carvedSign(cf, s)"):s.index("-- ---------------------------------------------------------------- placement")]
            self.assertIn('if typeof(cf) ~= "CFrame" then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(cf) ~= "CFrame"'), body.index('bx("Sign post"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
