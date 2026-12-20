"""Target 1 report names anwe/coby coords, 1.5 margin and one flip walk."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_report_target1(self) -> None:
        doc = report_text(self)
        self.assertIn("`anwe`", doc)
        self.assertIn("`coby`", doc)
        self.assertIn("(4064.0, 0.0, 798.0)", doc)
        self.assertIn("(4069.0, 0.0, 798.0)", doc)
        self.assertIn("1.5 stud", doc.lower())
        self.assertIn("flips once and stays", doc.lower())
        self.assertIn("101 steps", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
