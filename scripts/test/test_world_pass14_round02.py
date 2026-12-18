"""WalletLogic.spend rejects non-finite stored balance.

Fresh fault: spend() compared and subtracted the raw wallet[kind], so a string stored value errored the comparison and a NaN stored value passed the overdraw check and became NaN.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/WalletLogic.luau'
M = ROOT / 'projects/hidden-gems/Shared/WalletLogic.luau'


class T(unittest.TestCase):
    def test_spend_requires_finite_current(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function WalletLogic.spend('):s.index('-- Save round trip')]
            self.assertIn('\tlocal current = wallet[kind]\n\tif type(current) ~= "number" or current ~= current or current == math.huge or current == -math.huge or current < 0 then\n\t\treturn false, 0\n\tend\n\tlocal cost = math.floor(amount)', block, str(p))
            self.assertIn('\twallet[kind] = current - cost', block, str(p))
            self.assertLess(block.index('\tlocal current = wallet[kind]'), block.index('\tlocal cost = math.floor(amount)'), str(p))
            self.assertNotIn('wallet[kind] = wallet[kind] - cost', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
