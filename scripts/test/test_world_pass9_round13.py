"""World pass 9 round 13: WalletLogic add and spend reject non-number and non-finite amounts before arithmetic."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "WalletLogic.luau"

GUARD = 'if type(amount) ~= "number" or amount ~= amount or amount == math.huge or amount == -math.huge or amount <= 0 then'


class T(unittest.TestCase):
    def test_both_functions_guard_before_arithmetic(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            add = s[s.index("function WalletLogic.add("):s.index("-- Spend a whole")]
            spend = s[s.index("function WalletLogic.spend("):s.index("-- Save round trip")]
            self.assertIn(GUARD, add, str(p))
            self.assertIn(GUARD, spend, str(p))
            self.assertLess(add.index(GUARD), add.index("math.floor(amount)"), str(p))
            self.assertLess(spend.index(GUARD), spend.index("local cost = math.floor(amount)"), str(p))
            self.assertNotIn("local cost = math.floor(amount)\n\tif type(amount)", spend, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
