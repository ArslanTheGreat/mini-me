"""Target 4 FindTruth rebuilds correct labels and never collects a find."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_truth_no_collect_label_correct(self) -> None:
        doc = report_text(self)
        truth = read(TRUTH)
        self.assertNotIn("Cards.meet", truth)
        self.assertNotIn("takeFind", truth)
        label = truth_label_src(truth)
        self.assertIn("f.name", label)
        self.assertIn("f.rank", label)
        self.assertIn("f.rarity", label)
        self.assertIn("FindTruth", doc)
        self.assertIn("label must already be correct", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
