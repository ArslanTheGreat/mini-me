"""World pass 18 round 14: GreatTreeRoute.bridge guards inputs and a zero-length span."""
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
            self.assertIn("local function finiteNumber(v)", s, str(p))
            body = s[s.index("local function bridge(ax, ay, az, bx, by, bz, width)"):s.index("local function buildStops()")]
            self.assertIn('if not (finiteNumber(ax) and finiteNumber(ay) and finiteNumber(az) and finiteNumber(bx) and finiteNumber(by) and finiteNumber(bz) and finiteNumber(width)) then', body, str(p))
            self.assertIn('if span <= 0.001 then', body, str(p))
            self.assertLess(body.index('if not (finiteNumber(ax)'), body.index("local from = Vector3.new(ax, ay, az)"), str(p))
            self.assertLess(body.index('if span <= 0.001 then'), body.index("local dir = (to - from).Unit"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
