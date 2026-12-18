"""World pass 23 round 10: RusticLook.deck removes the duplicated local post assignment that breaks the module syntax."""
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
            a = s.index("local function deck(cf, size, parent)")
            body = s[a:s.index("local function stair(fromCf", a)]
            self.assertNotIn("local post = \t\t\tlocal post =", body, str(p))
            self.assertEqual(body.count("local post = part(\"Deck post\""), 1, str(p))
            self.assertLess(body.index("local post = part(\"Deck post\""), body.index("if post then"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
