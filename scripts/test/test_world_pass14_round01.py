"""WalletLogic.add sanitizes raw stored wallet value.

Fresh fault: add() added to (wallet[kind] or 0) and returned wallet[kind], so a string stored value errored the arithmetic and NaN or infinity came back out of a typed number.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/WalletLogic.luau'
M = ROOT / 'projects/hidden-gems/Shared/WalletLogic.luau'


class T(unittest.TestCase):
    def test_add_uses_sanitized_current(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function WalletLogic.add('):s.index('-- Spend a whole')]
            self.assertIn('\tlocal current = wallet[kind]\n\tif type(current) ~= "number" or current ~= current or current == math.huge or current == -math.huge or current < 0 then\n\t\tcurrent = 0\n\tend\n\twallet[kind] = math.floor(current) + math.floor(amount)', block, str(p))
            self.assertIn('return true, wallet[kind]', block, str(p))
            self.assertLess(block.index('if type(amount) ~= "number"'), block.index('\tlocal current = wallet[kind]'), str(p))
            self.assertLess(block.index('\tlocal current = wallet[kind]'), block.index('math.floor(current) + math.floor(amount)'), str(p))
            self.assertNotIn('wallet[kind] = (wallet[kind] or 0) + math.floor(amount)', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
