"""Target 1 Wallet.ensure and Save hydrate both carry the same one-time migration."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_wallet_and_save_migrate_once(self) -> None:
        report_text(self)
        wallet = read(WALLET)
        self.assertIn("local legacyG = p.glimmer", wallet)
        self.assertIn("p.wallet = { shards = 0, exp = math.floor(legacyG), lumen = 0 }", wallet)
        self.assertIn("elseif p.wallet.exp == nil then", wallet)
        self.assertIn("local old = p.wallet.glimmer", wallet)
        self.assertIn("p.wallet.exp = math.floor(old)", wallet)
        self.assertIn("p.wallet = Logic.normalise(p.wallet)", wallet)
        loaded = model_save_hydrate({"wallet": {"shards": 0, "glimmer": 3, "lumen": 0}, "glimmer": 3})
        self.assertEqual(loaded["wallet"]["exp"], 3)

if __name__ == "__main__":
    unittest.main(verbosity=2)
