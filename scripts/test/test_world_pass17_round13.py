"""World pass 17 round 13: WorldPaint.paintGroup rejects a non-Instance group."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/WorldPaint.luau'
M = ROOT / 'projects/hidden-gems/Server/WorldPaint.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function paintGroup(group, mode, tag)"):s.index("local function runBatch(index, names)")]
            self.assertIn('if typeof(group) ~= "Instance" then', body, str(p))
            self.assertIn('return 0, 0, 0, {}', body, str(p))
            self.assertLess(body.index('if typeof(group) ~= "Instance" then'), body.index("group:GetDescendants()"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
