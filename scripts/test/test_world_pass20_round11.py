"""World pass 20 round 11: Clutter.lanternStand guards cf and a nil housing."""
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
            body = s[s.index("local function lanternStand(cf, s)"):s.index("local function cuttingMat(cf, s)")]
            self.assertIn('if typeof(cf) ~= "CFrame" then', body, str(p))
            self.assertIn('if not housing then', body, str(p))
            self.assertLess(body.index('if not housing then'), body.index('light.Parent = housing'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
