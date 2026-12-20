"""Target 1 report names closest pair anwe and coby and one prompt at a time chain."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_target1_pair(self) -> None:
        doc = report_text(self)
        self.assertIn("`anwe`", doc)
        self.assertIn("`coby`", doc)
        self.assertIn("5.00 studs", doc)
        self.assertIn("one prompt at a time", doc.lower())
        self.assertIn("claim the nearer girl", doc.lower())
        self.assertIn("then claim her too", doc.lower())
        self.assertIn("both are met, each paid once", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
