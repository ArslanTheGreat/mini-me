"""Target 1 already correct: 1.5 stud sticky margin in watchFinds keeps one prompt."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_target1_source_margin(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        watch = watch66_src(server)
        self.assertIn("local PROMPT_SWITCH_MARGIN = 1.5", server)
        self.assertIn("bestDist + PROMPT_SWITCH_MARGIN >= currentDist", watch)
        self.assertIn("best = currentSpot", watch)
        self.assertIn("if currentSpot and best and currentSpot ~= best", watch)
        self.assertIn("target 1 already correct", doc.lower())
        self.assertIn("1.5 stud", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
