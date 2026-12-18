"""Map audit pass 36 round 6: Claim.payNow rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass36Round6(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Claim.payNow(')
            block = s[a:s.index('local function setPendingText(', a) + len('local function setPendingText(')]
            guard = 'if index ~= nil and (type(index) ~= "number" or index ~= index or index == math.huge or index == -math.huge or index ~= math.floor(index)) then\n\t\treturn "bad index"\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('for _, plot in ipairs(plots) do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
