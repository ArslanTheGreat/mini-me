"""Target 2 report covers both sides of midpoint and tap named girl."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_report_target2(self) -> None:
        doc = report_text(self)
        self.assertIn("anwe side", doc.lower())
        self.assertIn("coby side", doc.lower())
        self.assertIn("tap must take the girl the prompt names", doc.lower())
        self.assertIn("stale prompt", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
