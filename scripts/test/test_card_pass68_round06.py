"""Target 2 a save written before the rename loads the old Glimmer value under exp."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_old_save_loads_under_new_key(self) -> None:
        doc = report_text(self)
        save = read(SAVE)
        wallet = read(WALLET)
        self.assertIn("if type(p.wallet) == \"table\" and p.wallet.exp == nil then", save)
        self.assertIn("local old = p.wallet.glimmer", save)
        self.assertIn("p.wallet.exp = math.floor(old)", save)
        self.assertIn("p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))", save)
        self.assertIn("p.wallet = Logic.normalise(p.wallet)", save)
        self.assertIn("elseif p.wallet.exp == nil then", wallet)
        self.assertIn("local old = p.wallet.glimmer", wallet)
        old_wallet = model_hydrate_old_save({"wallet": {"shards": 5, "glimmer": 7, "lumen": 0}})
        self.assertEqual(old_wallet, {"shards": 5, "exp": 7, "lumen": 0})
        old_top = model_hydrate_old_save({"wallet": {"shards": 0, "exp": 2, "lumen": 0}, "glimmer": 20})
        self.assertEqual(old_top["exp"], 20)
        self.assertNotIn("glimmer", old_top)
        self.assertIn("old save", doc.lower())
        self.assertIn("under the new key", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
