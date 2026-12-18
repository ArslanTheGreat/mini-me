"""World pass 19 round 16: CreatureLife.clearOfSeams guards a bad point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/CreatureLife.luau'
M = ROOT / 'projects/hidden-gems/Server/CreatureLife.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function clearOfSeams(point): boolean"):s.index("-- A waypoint that stands clear of every seam")]
            self.assertIn('if typeof(point) ~= "Vector3" or point.X ~= point.X or point.Y ~= point.Y or point.Z ~= point.Z', body, str(p))
            self.assertIn('return false', body, str(p))
            self.assertLess(body.index('typeof(point) ~= "Vector3"'), body.index('for _, seam in ipairs(seams)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
