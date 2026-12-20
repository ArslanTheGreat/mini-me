"""Target 2 report records the switch margin value and stable midpoint check."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_target2_margin(self) -> None:
        doc = report_text(self)
        self.assertIn("PROMPT_SWITCH_MARGIN = 1.5", doc)
        self.assertIn("120 ticks", doc.lower())
        self.assertIn("no frame by frame switching", doc.lower())
        server = read(SERVER)
        self.assertIn("local PROMPT_SWITCH_MARGIN = 1.5", server)

if __name__ == "__main__":
    unittest.main(verbosity=2)
