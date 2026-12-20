"""Pass 67 report has TEST ONLY and outside-lane notes and all target sections."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_report_sections_notes(self) -> None:
        doc = report_text(self)
        for token in ("Card audit pass 67", "TEST ONLY", "0 Studio Play frames", "Save.hydrate",
                      "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)
        for header in ("## Target 1", "## Target 2", "## Target 3", "## Target 4"):
            self.assertIn(header, doc)
        self.assertIn("server 14 is right", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
