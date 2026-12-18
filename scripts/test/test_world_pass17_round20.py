"""World pass 17 round 20: RusticShapes.cloud guards its inputs like its sibling builders."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticShapes.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function cloud(pos, size, s, mist)"):s.index("local GROUPS = {")]
            self.assertIn('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(pos) ~= "Vector3"'), body.index("local w = math.max(size.X, size.Z)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
