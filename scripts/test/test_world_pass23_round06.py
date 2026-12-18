"""World pass 23 round 6: RusticLook.lanternAt guards cf and parent before using them."""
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
            a = s.index("local function lanternAt(cf, parent, big)")
            body = s[a:s.index("local function brazierAt(", a)]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn("math.abs(cf.Z) == math.huge then", body, str(p))
            self.assertLess(body.index('if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then'), body.index('folder("Lanterns", parent)'), str(p))
            self.assertLess(body.index("math.abs(cf.Z) == math.huge then"), body.index('cf * CFrame.new(0, 3.4, 0)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
