"""Target 2 and 4 chain: take pays exp, HUD reads W_EXP and old save round-trips as exp."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_full_chain_model(self) -> None:
        report_text(self)
        sources = hud_sources()
        attrs = {}
        wallet, hud = model_take_and_read(attrs, sources)
        self.assertEqual(wallet["exp"], 3)
        self.assertEqual(attrs["W_EXP"], 3)
        self.assertEqual(hud, 3)
        old = model_hydrate_old_save({"wallet": {"shards": 25, "glimmer": 3, "lumen": 0}})
        self.assertEqual(old, {"shards": 25, "exp": 3, "lumen": 0})
        attrs2 = {"W_EXP": old["exp"]}
        self.assertEqual(model_hud_read(attrs2, "EXP", sources), 3)

if __name__ == "__main__":
    unittest.main(verbosity=2)
