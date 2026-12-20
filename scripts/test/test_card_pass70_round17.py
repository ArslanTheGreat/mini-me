"""Pass 70 report sections TEST ONLY and outside-lane notes and mirrors."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_report_rules(self) -> None:
        doc = report_text(self)
        self.assertIn("Card Audit Pass 70", doc)
        self.assertIn("TEST ONLY", doc)
        self.assertIn("0 Studio Play frames", doc)
        for header in ("## Target 1", "## Target 2", "## Target 3", "## Target 4"):
            self.assertIn(header, doc)
        for token in ("Save.hydrate", "HG_TalkOpen", "16 against server 14", "server 14 is right"):
            self.assertIn(token, doc)
        for a, b in ((ART, MAP_ART), (ROSTER, MAP_ROSTER), (SERVER, MAP_SERVER), (CLIENT, MAP_CLIENT),
                     (TRUTH, MAP_TRUTH), (GROUND_SERVER, MAP_GROUND_SERVER)):
            mirror(self, a, b)

if __name__ == "__main__":
    unittest.main(verbosity=2)
