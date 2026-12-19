"""Pass 63 round 03: the report lists every missing art path and matches the real filesystem."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_report_lists_all_missing_art(self) -> None:
        actual = missing_art_paths()
        self.assertEqual(len(actual), 43)
        doc = report_text(self)
        listed = report_missing(doc)
        self.assertEqual(len(listed), 43)
        self.assertEqual(sorted(listed), sorted(actual))

if __name__ == "__main__":
    unittest.main(verbosity=2)
