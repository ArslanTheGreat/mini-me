"""World pass 20 round 14: Clutter.ropeCoil guards cf and a nil coil part."""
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
            body = s[s.index("local function ropeCoil(cf, s)"):s.index("local function pulleyBasket(cf, s)")]
            self.assertIn('if typeof(cf) ~= "CFrame" then', body, str(p))
            self.assertIn('if p then', body, str(p))
            self.assertLess(body.index('if p then'), body.index('p.Shape = Enum.PartType.Cylinder'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
