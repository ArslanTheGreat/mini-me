"""World pass 19 round 6: RusticLook.scaffold guards x, y, z and parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function scaffold(x, y, z, parent)"):s.index("local function bellPost(x, z, top, parent)")]
            self.assertIn('if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" or typeof(parent) ~= "Instance"', body, str(p))
            self.assertIn('return false', body, str(p))
            self.assertLess(body.index('typeof(parent) ~= "Instance"'), body.index('local cf = CFrame.new(x, y, z)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
