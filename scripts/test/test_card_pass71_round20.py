"""Pass 71 final report roster and proof complete."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_final_report(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("one real proof", doc.lower())
        self.assertIn("fail-first", doc.lower())
        mirror(self, COMP, MAP_COMP)

if __name__ == "__main__":
    unittest.main(verbosity=2)
