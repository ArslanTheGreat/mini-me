"""World pass 17 round 12: WorldPaint.inCharacter rejects a non-Instance input."""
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
            body = s[s.index("local function inCharacter(d)"):s.index("local function modeOfAncestors(d)")]
            self.assertIn('if typeof(d) ~= "Instance" then', body, str(p))
            self.assertIn('return false', body, str(p))
            self.assertLess(body.index('if typeof(d) ~= "Instance" then'), body.index('d:FindFirstAncestorOfClass("Model")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
