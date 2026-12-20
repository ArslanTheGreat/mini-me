"""Pass 68 report has TEST ONLY, outside-lane notes and all targets."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_sections_notes(self) -> None:
        doc = report_text(self)
        self.assertIn("card audit pass 68", doc.lower())
        for token in ("TEST ONLY", "0 Studio Play frames", "Save.hydrate",
                      "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)
        for header in ("## Target 1", "## Target 2", "## Target 3", "## Target 4"):
            self.assertIn(header, doc)
        self.assertIn("server 14 is right", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
