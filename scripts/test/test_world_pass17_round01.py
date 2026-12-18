"""World pass 17 round 1: Zones.contains guards malformed volume and point tables."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/Zones.luau'
M = ROOT / 'projects/hidden-gems/Shared/Zones.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function Zones.contains(volume, point): boolean"):s.index("-- The volume a point sits in")]
            self.assertIn('if type(volume) ~= "table" or type(point) ~= "table" then', body, str(p))
            self.assertIn('if type(lo) ~= "table" or type(hi) ~= "table" then', body, str(p))
            self.assertIn('if type(p.x) ~= "number" or type(p.y) ~= "number" or type(p.z) ~= "number" then', body, str(p))
            self.assertIn('if type(lo.x) ~= "number"', body, str(p))
            self.assertIn('if type(hi.x) ~= "number"', body, str(p))
            self.assertLess(body.index('type(volume) ~= "table"'), body.index("local lo = volume.min"), str(p))
            self.assertLess(body.index('type(p.x) ~= "number"'), body.index("return p.x >= lo.x"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
