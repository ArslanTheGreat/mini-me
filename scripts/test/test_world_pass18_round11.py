"""World pass 18 round 11: Clutter.clusterOn guards a non-number face."""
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
            body = s[s.index("local function clusterOn(fn, pos, face, s, seat, ...)"):s.index("local function cluster(fn, pos, face, s, ...)")]
            self.assertIn('if type(fn) ~= "function" or typeof(pos) ~= "Vector3" or type(face) ~= "number" or face ~= face or math.abs(face) == math.huge then', body, str(p))
            self.assertIn('return 0', body, str(p))
            self.assertLess(body.index('type(face) ~= "number"'), body.index("math.rad(face)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
