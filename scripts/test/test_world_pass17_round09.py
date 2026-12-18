"""World pass 17 round 9: RusticLook.deck checks a nil deck or rail part before writing it."""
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
            body = s[s.index("local function deck(cf, size, parent)"):s.index("local function stair(fromCf")]
            self.assertIn('local top = part("Timber deck"', body, str(p))
            self.assertIn('if not top then\n\t\treturn false\n\tend', body, str(p))
            self.assertIn('if rail then\n\t\t\trail.CanCollide = true\n\t\tend', body, str(p))
            self.assertLess(body.index("if not top then"), body.index("top.CanCollide = true"), str(p))
            self.assertLess(body.index("if rail then"), body.index("top.CanCollide = true") if False else body.index("stats.props += 1"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
