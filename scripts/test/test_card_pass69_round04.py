"""Target 1 a save already on exp stays untouched."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_exp_save_untouched(self) -> None:
        report_text(self)
        raw = {"wallet": {"shards": 9, "exp": 11, "lumen": 4}}
        loaded = model_save_hydrate(raw)
        self.assertEqual(loaded["wallet"], {"shards": 9, "exp": 11, "lumen": 4})
        stale = model_save_hydrate({"wallet": {"shards": 9, "exp": 11, "lumen": 4}, "glimmer": 5})
        self.assertEqual(stale["wallet"]["exp"], 11)
        self.assertEqual(stale["wallet"]["lumen"], 4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
