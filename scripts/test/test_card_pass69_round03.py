"""Target 1 loading the same old save twice keeps the same exp value once."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_load_same_old_save_twice(self) -> None:
        report_text(self)
        raw = {"wallet": {"shards": 5, "glimmer": 7, "lumen": 2}, "glimmer": 7}
        first = model_save_hydrate(raw)
        second = model_save_hydrate(raw)
        self.assertEqual(first["wallet"], second["wallet"])
        self.assertEqual(second["wallet"]["exp"], 7)
        again = model_save_hydrate(first)
        self.assertEqual(again["wallet"], first["wallet"])
        self.assertEqual(again["wallet"]["exp"], 7)

if __name__ == "__main__":
    unittest.main(verbosity=2)
