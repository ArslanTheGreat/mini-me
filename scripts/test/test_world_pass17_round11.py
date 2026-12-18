"""World pass 17 round 11: WorldPaint.isPlain rejects a non-BasePart Instance."""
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
            body = s[s.index("local function isPlain(d)"):s.index("local function modeFor(name)")]
            self.assertIn('if typeof(d) ~= "Instance" or not d:IsA("BasePart") or d:IsA("Terrain") then', body, str(p))
            self.assertNotIn('if typeof(d) ~= "Instance" then', body, str(p))
            self.assertLess(body.index('not d:IsA("BasePart")'), body.index("local c = d.Color"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
