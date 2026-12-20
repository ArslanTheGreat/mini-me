"""Target 3 report covers Config, Guidance and DiverIntro exact lines and edits nothing outside lane."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_report_aliases_and_lane(self) -> None:
        doc = report_text(self)
        for token in ("Config.luau:304", "Guidance.luau:246", "Guidance.luau:247",
                      "Guidance.luau:313", "Guidance.luau:314", "DiverIntro.luau:159"):
            self.assertIn(token, doc)
        self.assertIn("report only", doc.lower())
        self.assertIn("edit nothing outside", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
