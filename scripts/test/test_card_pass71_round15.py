"""Target 4 already correct line records the check run for B hide in a party of three."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_report_target4_already(self) -> None:
        doc = report_text(self)
        block = doc[doc.index("## Target 4"):]
        self.assertIn("already correct", block.lower())
        for token in ("B hide", "three", "slots", "enforceSingleCards", "no duplicate", "no missing"):
            self.assertIn(token.lower(), block.lower(), token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
