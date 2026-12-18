"""World pass 13 round 1: WalletLogic.balance sanitizes a raw stored wallet value.

Fresh fault: balance() returned wallet[kind] or 0 straight out, so a string, NaN or infinite
stored value came back from a typed number reader.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "WalletLogic.luau"


class T(unittest.TestCase):
    def test_balance_returns_only_finite_numbers(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function WalletLogic.balance("):s.index("-- Add a whole")]
            guard = 'if type(raw) ~= "number" or raw ~= raw or raw == math.huge or raw == -math.huge then'
            self.assertIn("local raw = wallet[kind]", block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertIn("return raw", block, str(p))
            self.assertNotIn("return wallet[kind] or 0", block, str(p))
            self.assertLess(block.index("local raw = wallet[kind]"), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index("return raw"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
