"""Pass 71 report rules TEST ONLY protected lane and mirrors."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_report_rules(self) -> None:
        doc = report_text(self)
        self.assertIn("Card Audit Pass 71", doc)
        self.assertIn("TEST ONLY", doc)
        self.assertIn("0 Studio Play frames", doc)
        for header in ("## Target 1", "## Target 2", "## Target 3", "## Target 4"):
            self.assertIn(header, doc)
        for a, b in ((ART, MAP_ART), (ROSTER, MAP_ROSTER), (SERVER, MAP_SERVER), (CLIENT, MAP_CLIENT),
                     (TRUTH, MAP_TRUTH), (GROUND_SERVER, MAP_GROUND_SERVER), (COMP, MAP_COMP)):
            mirror(self, a, b)

if __name__ == "__main__":
    unittest.main(verbosity=2)
