"""World pass 20 round 4: RusticLook.lanternString guards its inputs and a nil pane."""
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
            body = s[s.index("local function lanternString(x1, x2, z, y, parent)"):s.index("local function cart(x, z, top, parent)")]
            self.assertIn('if type(x1) ~= "number" or type(x2) ~= "number" or type(z) ~= "number" or type(y) ~= "number" or typeof(parent) ~= "Instance"', body, str(p))
            self.assertIn('if typeof(g) ~= "Instance" then', body, str(p))
            self.assertIn('if not pane then', body, str(p))
            self.assertLess(body.index('if not pane then'), body.index('light.Parent = pane'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
