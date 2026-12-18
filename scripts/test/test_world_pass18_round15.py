"""World pass 18 round 15: GreatTreeRoute.flight guards its inputs."""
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
            body = s[s.index("local function flight(x0, y0, x1, y1, z, width)"):s.index("-- a flight of steps from (x0,y0) to (x1,y1) along -Z or +Z")]
            self.assertIn('if not (finiteNumber(x0) and finiteNumber(y0) and finiteNumber(x1) and finiteNumber(y1) and finiteNumber(z) and finiteNumber(width)) then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('if not (finiteNumber(x0)'), body.index("local dy = y1 - y0"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
