"""Map audit pass 35 round 10 (combined world pass 16 remaining): DeepWell buildGirl rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepWell.luau"
M = ROOT / "projects/hidden-gems/Server/DeepWell.luau"


class MapPass35Round10(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function buildGirl(')
            block = s[a:s.index('DeepWell.girls = {}', a)]
            guard = 'if type(girl) ~= "table" or type(girl.id) ~= "string" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local look = GIRL_LOOK[girl.id] or {}'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
