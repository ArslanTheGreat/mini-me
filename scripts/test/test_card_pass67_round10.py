"""Target 3 full party swap report says already correct with check."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_target3_report_already_correct(self) -> None:
        doc = report_text(self)
        self.assertIn("target 3 already correct", doc.lower())
        self.assertIn("full party", doc.lower())
        self.assertIn("edge cards", doc.lower())
        self.assertIn("server accepts only met roster ids", doc.lower())
        self.assertIn("redrawn from the clean party", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
