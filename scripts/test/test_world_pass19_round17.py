"""World pass 19 round 17: CreatureLife.safeWaypoint guards home and range."""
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
            body = s[s.index("local function safeWaypoint(home, range)"):s.index("-- A creature never leaves its own area")]
            self.assertIn('if typeof(home) ~= "Vector3" or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or range < 0 then', body, str(p))
            self.assertIn('return home', body, str(p))
            self.assertLess(body.index('typeof(home) ~= "Vector3"'), body.index('for _ = 1, 8 do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
