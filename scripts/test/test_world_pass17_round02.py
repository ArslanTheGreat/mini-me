"""World pass 17 round 2: Zones.of guards a non-table volumes argument."""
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
            body = s[s.index("function Zones.of(point, volumes): string"):s.index("function Zones.isDark")]
            self.assertIn('local set = if type(volumes) == "table" then volumes else Zones.volumes', body, str(p))
            self.assertIn('if type(set) ~= "table" then', body, str(p))
            self.assertIn('local volume = if type(set) == "table" then set[key] else nil', body, str(p))
            self.assertNotIn('local set = volumes or Zones.volumes', body, str(p))
            self.assertNotIn('local volume = set[key]', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
