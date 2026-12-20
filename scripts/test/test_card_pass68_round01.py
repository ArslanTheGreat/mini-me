"""Target 1 live wallet keys are shards, exp and lumen; glimmer is not an active key."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_live_wallet_keys(self) -> None:
        doc = report_text(self)
        logic = read(WALLET_LOGIC)
        self.assertIn('WalletLogic.KINDS = { "shards", "exp", "lumen" }', logic)
        self.assertIn('WalletLogic.NAMES = { shards = "Shards", exp = "EXP", lumen = "Lumen" }', logic)
        self.assertIn("return { shards = 0, exp = 0, lumen = 0 }", logic)
        self.assertEqual(wallet_logic_kinds(), ["shards", "exp", "lumen"])
        self.assertEqual(wallet_attrs(), {"shards": "W_Shards", "exp": "W_EXP", "lumen": "W_Lumen"})
        self.assertNotIn("glimmer", between(logic, "local WalletLogic = {}", "function WalletLogic.balance").lower())
        self.assertIn("walletlogic.luau", doc.lower())
        self.assertIn("exp", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
