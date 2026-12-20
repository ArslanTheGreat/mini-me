"""Target 2 glimmer is refused by the live wallet after normalise while old values move to exp."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_glimmer_not_payable_live(self) -> None:
        report_text(self)
        logic = read(WALLET_LOGIC)
        self.assertNotIn("glimmer", between(logic, "function WalletLogic.blank", "function WalletLogic.balance").lower())
        old = model_hydrate_old_save({"wallet": {"shards": 1, "glimmer": 3, "lumen": 0}})
        ok, balance = model_wallet_add(old, "glimmer", 3)
        self.assertFalse(ok)
        self.assertEqual(balance, 0)
        ok2, balance2 = model_wallet_add(old, "exp", 3)
        self.assertTrue(ok2)
        self.assertEqual(balance2, 6)
        self.assertEqual(set(old), {"shards", "exp", "lumen"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
