"""Pass 66 report has required TEST ONLY and outside-lane notes."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_sections_notes(self) -> None:
        doc = report_text(self)
        for token in ("Card audit pass 66", "TEST ONLY", "0 Studio Play frames", "Save.hydrate",
                      "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)
        for header in ("## Target 1", "## Target 2", "## Target 3", "## Target 4",
                       "### All 59 overlapping pairs (under 14 studs)",
                       "### Pairs that would move at 28 stud minimum (94)",
                       "### Additional pairs between 14 and 28 studs (35)"):
            self.assertIn(header, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
