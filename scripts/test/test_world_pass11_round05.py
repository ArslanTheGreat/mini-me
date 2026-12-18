"""World pass 11 round 5: WalletLogic rejects non-table wallets and non-string kinds.

Fresh fault: balance, add, spend and held indexed any wallet value and used any kind as a table
key, so nil/string wallets errored and table kinds silently missed; roundTrip errored on a
non-table wallet.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "WalletLogic.luau"


class T(unittest.TestCase):
    def test_non_table_wallet_and_non_string_kind_are_guarded(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            bal = s[s.index("function WalletLogic.balance("):s.index("-- Add a whole")]
            add = s[s.index("function WalletLogic.add("):s.index("-- Spend a whole")]
            spend = s[s.index("function WalletLogic.spend("):s.index("-- Save round trip")]
            trip = s[s.index("function WalletLogic.roundTrip("):s.index("-- What the HUD shows")]
            held = s[s.index("function WalletLogic.held("):s.rindex("return WalletLogic")]
            wguard = 'if type(wallet) ~= "table" or type(kind) ~= "string" then'
            self.assertIn(wguard + "\n\t\treturn 0\n\tend", bal, str(p))
            self.assertIn(wguard + "\n\t\treturn false, 0\n\tend", add, str(p))
            self.assertIn(wguard + "\n\t\treturn false, 0\n\tend", spend, str(p))
            self.assertLess(bal.index(wguard), bal.index("wallet[kind]"), str(p))
            self.assertLess(add.index(wguard), add.index("wallet[kind]"), str(p))
            self.assertLess(spend.index(wguard), spend.index("wallet[kind]"), str(p))
            self.assertIn('if type(wallet) ~= "table" then\n\t\treturn WalletLogic.blank()\n\tend', trip, str(p))
            self.assertLess(trip.index('if type(wallet) ~= "table" then'), trip.index("wallet[kind]"), str(p))
            self.assertIn('if type(wallet) ~= "table" then\n\t\treturn out\n\tend', held, str(p))
            self.assertLess(held.index('if type(wallet) ~= "table" then'), held.index("wallet[kind]"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
