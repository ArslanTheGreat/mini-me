"""World pass 17 round 15: Clutter.seeded guards non-number and non-finite coordinates."""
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
            body = s[s.index("local function seeded(x, z)"):s.index("-- ---------------------------------------------------------------- street pieces")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number"', body, str(p))
            self.assertIn('return 0', body, str(p))
            self.assertLess(body.index('if type(x) ~= "number"'), body.index("math.floor(x * 3.1 + z * 5.7)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
