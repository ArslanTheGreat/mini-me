"""World pass 16 round 1: WalletLogic.balance clamps a negative stored balance to zero.

Fresh fault: balance() returned a finite negative stored value raw, so a typed number reader
handed a negative balance to the HUD and the shop.
"""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/WalletLogic.luau'
M = ROOT / 'projects/hidden-gems/Shared/WalletLogic.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function WalletLogic.balance("):s.index("-- Add a whole")]
            self.assertIn("if raw < 0 then\n\t\treturn 0\n\tend", block, str(p))
            self.assertLess(block.index("local raw = wallet[kind]"), block.index("if raw < 0 then"), str(p))
            self.assertLess(block.index("if raw < 0 then"), block.index("return raw"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
