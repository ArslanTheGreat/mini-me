"""Map audit pass 35 round 4 (combined world pass 16 remaining): DeepWell state rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepWell.luau"
M = ROOT / "projects/hidden-gems/Server/DeepWell.luau"


class MapPass35Round4(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function DeepWell.state(')
            block = s[a:s.index('local function safeWhole(', a)]
            guard = 'if typeof(player) ~= "Instance" then\n\t\treturn { dust = 0, cost = DeepWell.COST, pityA = 0, pityS = 0, pulls = 0, collection = {} }\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local p = profiles[player]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
