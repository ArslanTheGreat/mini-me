"""Pass 72 report keeps outside-lane notes reported only and mirror."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_report_outside_notes(self) -> None:
        doc = report_text(self)
        for token in ("Save.hydrate", "HG_TalkOpen", "16 against server 14", "server 14 is right", "reported only"):
            self.assertIn(token, doc)
        self.assertIn("GirlCompanions.luau", doc)
        mirror(self, COMP, MAP_COMP)

if __name__ == "__main__":
    unittest.main(verbosity=2)
