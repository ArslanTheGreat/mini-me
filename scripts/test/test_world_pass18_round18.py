"""World pass 18 round 18: CreatureLife.step guards a malformed entry and kind table."""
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
            body = s[s.index("local function step(entry, dt, now)"):s.index("-- The lantern fungus: the cap shuts")]
            self.assertIn('if type(entry) ~= "table" or typeof(entry.model) ~= "Instance" then', body, str(p))
            self.assertIn('if type(entry.kind) ~= "table" then', body, str(p))
            self.assertLess(body.index('type(entry) ~= "table"'), body.index("local model = entry.model"), str(p))
            self.assertLess(body.index('if type(entry.kind) ~= "table" then'), body.index("local position = model:GetPivot().Position"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
