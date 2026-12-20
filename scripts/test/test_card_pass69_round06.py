"""Target 1 old save keeps shards and lumen while converting glimmer to exp."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_old_save_keeps_other_keys(self) -> None:
        report_text(self)
        loaded = model_save_hydrate({"wallet": {"shards": 25, "glimmer": 3, "lumen": 8}, "glimmer": 3})
        self.assertEqual(loaded["wallet"], {"shards": 25, "exp": 3, "lumen": 8})
        self.assertEqual(set(loaded["wallet"]), {"shards", "exp", "lumen"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
