"""Pass 66 report size audit matches computed 59 and 94 pairs and 29 non-mine spots."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_counts_exact(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(NON_MINE), 29)
        self.assertEqual(len(overlapping()), 59)
        self.assertEqual(len(moving_pairs()), 94)
        self.assertEqual(len(section_lines(doc, "### All 59 overlapping pairs (under 14 studs)")), 59)
        self.assertEqual(len(section_lines(doc, "### Pairs that would move at 28 stud minimum (94)")), 94)
        self.assertEqual(len(section_lines(doc, "### Additional pairs between 14 and 28 studs (35)")), 35)
        self.assertEqual(geometry_bad(), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
