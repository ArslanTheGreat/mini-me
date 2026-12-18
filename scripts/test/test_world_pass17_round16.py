"""World pass 17 round 16: Clutter.distToSegment rejects non-finite vectors."""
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
            body = s[s.index("local function distToSegment(p, a, b)"):s.index("local function blocked(pos)")]
            self.assertIn('local function finite(v)', body, str(p))
            self.assertIn('if typeof(p) ~= "Vector3" or typeof(a) ~= "Vector3" or typeof(b) ~= "Vector3" or not finite(p) or not finite(a) or not finite(b) then', body, str(p))
            self.assertLess(body.index("local function finite(v)"), body.index("return math.huge"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
