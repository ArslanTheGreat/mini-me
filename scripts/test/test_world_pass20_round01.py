"""World pass 20 round 1: TreeRoute.byId guards id and malformed stop rows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/TreeRoute.luau'
M = ROOT / 'projects/hidden-gems/Shared/TreeRoute.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function TreeRoute.byId(id)"):]
            self.assertIn('if type(id) ~= "string" then', body, str(p))
            self.assertIn('if type(s) == "table" and s.id == id then', body, str(p))
            self.assertLess(body.index('type(id) ~= "string"'), body.index('for _, s in ipairs(TreeRoute.stops)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
