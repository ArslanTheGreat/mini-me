"""World pass 18 round 17: CreatureLife.inArea guards home, point and range."""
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
            body = s[s.index("local function inArea(home, point, range)"):s.index("local function collect()")]
            self.assertIn('if typeof(home) ~= "Vector3" or typeof(point) ~= "Vector3" or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge', body, str(p))
            self.assertIn('return point', body, str(p))
            self.assertLess(body.index('typeof(home) ~= "Vector3"'), body.index("local flat = Vector2.new(point.X - home.X"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
