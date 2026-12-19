"""World pass 19 round 11: Clutter.cyl guards radius/height and a nil bx part."""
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
            body = s[s.index("local function cyl(name, cf, radius, height, colour, material, collide)"):s.index("local function seeded(x, z)")]
            self.assertIn('if type(radius) ~= "number" or type(height) ~= "number" or radius ~= radius or height ~= height or math.abs(radius) == math.huge or math.abs(height) == math.huge then', body, str(p))
            self.assertIn('if not p then', body, str(p))
            self.assertLess(body.index('if not p then'), body.index('p.Shape = Enum.PartType.Cylinder'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
