"""World pass 22 round 20: RusticLook.shrine checks the candle flame before making its light."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function shrine(")
            body = s[a:s.index("local function cratesAndSacks(", a)]
            self.assertIn("if flame then", body, str(p))
            self.assertLess(body.index("if flame then"), body.index("light.Parent = flame"), str(p))
            self.assertLess(body.index("if flame then"), body.index("flicker(flame, light"), str(p))
            self.assertLess(body.index('Instance.new("PointLight")'), body.index("light.Parent = flame"), str(p))
            self.assertIn("stats.lanterns += 1", body[body.index("light.Parent = flame"):], str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
