"""Target 3 report names travel door, three companions, same slots and no left behind."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_report_target3(self) -> None:
        doc = report_text(self)
        for token in ("Target 3", "travel door", "three", "same slots", "left behind", "BETA_TravelAt", "BETA_TravelNote", "enforceSingleCards"):
            self.assertIn(token.lower(), doc.lower(), token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
