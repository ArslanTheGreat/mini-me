"""World pass 19 round 14: GreatTreeRoute.stairZ guards its six numbers."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/GreatTreeRoute.luau'
M = ROOT / 'projects/hidden-gems/Server/GreatTreeRoute.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function stairZ(x, y0, z0, y1, z1, width)"):s.index("-- a rope bridge along +X or -Z")]
            self.assertIn('if not (finiteNumber(x) and finiteNumber(y0) and finiteNumber(z0) and finiteNumber(y1) and finiteNumber(z1) and finiteNumber(width)) then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('if not (finiteNumber(x)'), body.index('local dy = y1 - y0'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
