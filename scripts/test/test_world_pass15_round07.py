"""World pass 15 round 7: SeamRush.start sanitizes PAY print values.

Fresh fault: the ready print read SeamRush.PAY.timber, dark and vault raw and passed them to %d, so a rushPay table missing a key or holding a non-number errored the end of start."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/SeamRush.luau'
M = ROOT / 'projects/hidden-gems/Server/SeamRush.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function SeamRush.start(cavern)'):]
            self.assertIn('local function payOf(key)', block, str(p))
            self.assertIn('local v = SeamRush.PAY[key]', block, str(p))
            self.assertIn('if type(v) == "number" and v == v and math.abs(v) ~= math.huge then', block, str(p))
            self.assertIn('local payTimber, payDark, payVault = payOf("timber"), payOf("dark"), payOf("vault")', block, str(p))
            self.assertIn('SeamRush.OPEN, payTimber, payDark, payVault))', block, str(p))
            self.assertNotIn('SeamRush.OPEN, SeamRush.PAY.timber, SeamRush.PAY.dark, SeamRush.PAY.vault', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
