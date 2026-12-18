"""World pass 15 round 11: WalletLogic.add sanitizes the returned stored balance on an invalid amount.

Fresh fault: the invalid amount branch of add returned wallet[kind] raw, so a string stored value came back from a typed number return."""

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
            block = s[s.index('function WalletLogic.add('):s.index('-- Spend a whole, positive amount')]
            self.assertIn('local stored = wallet[kind]', block, str(p))
            self.assertIn('if type(stored) ~= "number" or stored ~= stored or stored == math.huge or stored == -math.huge or stored < 0 then', block, str(p))
            self.assertIn('return false, math.floor(stored)', block, str(p))
            self.assertNotIn('return false, wallet[kind] or 0', block, str(p))
            self.assertLess(block.index('local stored = wallet[kind]'), block.index('return false, math.floor(stored)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
