"""World pass 19 round 13: GreatTreeRoute.deck guards its numbers."""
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
            body = s[s.index("local function deck(cx, cy, cz, w, d)"):s.index("-- a flight of steps from (x0,y0) to (x1,y1) along +X")]
            self.assertIn('if not (finiteNumber(cx) and finiteNumber(cy) and finiteNumber(cz) and finiteNumber(w) and finiteNumber(d)) then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('if not (finiteNumber(cx)'), body.index('part("Route deck"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
