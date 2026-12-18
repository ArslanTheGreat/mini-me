"""World pass 19 round 4: RusticLook.deck checks a nil post before touching it."""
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
            body = s[s.index("local function deck(cf, size, parent)"):s.index("local function stair(fromCf, steps, rise, run, parent)")]
            self.assertIn('if post then', body, str(p))
            self.assertIn('post.CanCollide = true', body, str(p))
            self.assertLess(body.index('if post then'), body.index('post.CanCollide = true'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
