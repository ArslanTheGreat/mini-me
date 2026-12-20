"""Target 3 report names plinth, prompt, label and same-as-NPC avoidance."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_report_target3(self) -> None:
        doc = report_text(self)
        for token in ("Target 3", "plinth", "find prompt", "world label", "same", "NPC_CLEARANCE", "4.5", "Find ", "Crest "):
            self.assertIn(token.lower(), doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
