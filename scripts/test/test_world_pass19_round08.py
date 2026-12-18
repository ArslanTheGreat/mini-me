"""World pass 19 round 8: WorldPaint.classifyBuilt rejects a non-BasePart value."""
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
            body = s[s.index("local function classifyBuilt(p)"):s.index("-- Nature: moss, timber greens")]
            self.assertIn('if typeof(p) ~= "Instance" or not p:IsA("BasePart") then', body, str(p))
            self.assertIn('return P.stoneGrey, M.Slate', body, str(p))
            self.assertLess(body.index('not p:IsA("BasePart")'), body.index('local n = string.lower(p.Name)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
