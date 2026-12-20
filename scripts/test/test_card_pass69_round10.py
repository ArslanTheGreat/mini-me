"""Target 2 report states every string was checked and records the count."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_report_string_count(self) -> None:
        doc = report_text(self)
        self.assertIn("every string", doc.lower())
        self.assertIn(str(len(all_lane_strings())), doc)
        self.assertIn("no card text", doc.lower())
        self.assertIn("glimmer", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
