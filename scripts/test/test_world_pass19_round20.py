"""World pass 19 round 20: Zones.box guards its six box numbers."""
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
            body = s[s.index("function Zones.box(minX: number, minY: number, minZ: number, maxX: number, maxY: number, maxZ: number)"):]
            self.assertIn('if type(minX) ~= "number" or type(minY) ~= "number" or type(minZ) ~= "number" or type(maxX) ~= "number" or type(maxY) ~= "number" or type(maxZ) ~= "number"', body, str(p))
            self.assertIn('return { min = { x = 0, y = 0, z = 0 }, max = { x = 0, y = 0, z = 0 } }', body, str(p))
            self.assertLess(body.index('type(minX) ~= "number"'), body.index('min = { x = minX, y = minY, z = minZ }'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
