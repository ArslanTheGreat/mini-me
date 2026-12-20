"""Pass 67 report exact counts and 29 non-mine audit stays intact."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_report_counts(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(NON_MINE), 29)
        self.assertEqual(len(overlapping()), 59)
        self.assertEqual(walk_line()[-1]["id"], "coby")
        self.assertEqual(flips(walk_line()), 1)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("0 Studio Play frames", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
