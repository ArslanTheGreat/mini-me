"""World pass 18 round 2: RusticFinish.goods guards pos, size and seed like petals."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticFinish.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticFinish.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function goods(pos, size, s)"):s.index("local function housing(pos, size, s)")]
            self.assertIn('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(pos) ~= "Vector3"'), body.index('part("Goods box"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
