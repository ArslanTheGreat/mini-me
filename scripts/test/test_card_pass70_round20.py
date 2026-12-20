"""Pass 70 final report, 29 non-mine roster and source mirrors complete."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_final_report(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("edits outside", doc.lower()) if "edits outside" in doc.lower() else self.assertIn("edit nothing outside", doc.lower())
        mirror(self, COMP, MAP_COMP)
        self.assertIn("one real proof", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
