"""World pass 20 round 2: TreeSpots.spotsFor guards a non-string owner."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/TreeSpots.luau'
M = ROOT / 'projects/hidden-gems/Shared/TreeSpots.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function TreeSpots.spotsFor(owner: string)"):]
            self.assertIn('if type(owner) ~= "string" then', body, str(p))
            self.assertIn('return {}', body, str(p))
            self.assertLess(body.index('type(owner) ~= "string"'), body.index('for _, p in ipairs(folder():GetChildren())'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
