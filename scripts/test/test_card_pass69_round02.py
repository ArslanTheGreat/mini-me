"""Target 1 wallet.glimmer plus top-level glimmer converts once with no double count."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_old_both_glimmer_no_double(self) -> None:
        report_text(self)
        save = read(SAVE)
        self.assertIn("p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))", save)
        loaded = model_save_hydrate({"wallet": {"shards": 5, "glimmer": 7, "lumen": 2}, "glimmer": 7})
        self.assertEqual(loaded["wallet"], {"shards": 5, "exp": 7, "lumen": 2})
        self.assertNotEqual(loaded["wallet"]["exp"], 14)
        high = model_save_hydrate({"wallet": {"shards": 0, "glimmer": 5, "lumen": 0}, "glimmer": 20})
        self.assertEqual(high["wallet"]["exp"], 20)

if __name__ == "__main__":
    unittest.main(verbosity=2)
