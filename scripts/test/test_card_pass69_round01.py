"""Target 1 old save wallet.glimmer converts to exp once."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_old_wallet_glimmer_once(self) -> None:
        report_text(self)
        save = read(SAVE)
        self.assertIn("if type(p.wallet) == \"table\" and p.wallet.exp == nil then", save)
        self.assertIn("local old = p.wallet.glimmer", save)
        self.assertIn("p.wallet.exp = math.floor(old)", save)
        loaded = model_save_hydrate({"wallet": {"shards": 4, "glimmer": 7, "lumen": 0}})
        self.assertEqual(loaded["wallet"], {"shards": 4, "exp": 7, "lumen": 0})
        self.assertNotIn("glimmer", loaded["wallet"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
