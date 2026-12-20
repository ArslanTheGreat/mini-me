"""Card Audit Pass 80 round 04: real card text strings from pass 79 appear in the new rows."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round04(self) -> None:
        doc = txt(DOC)
        joined = "".join(section(lab) for lab in NEW_LABELS)
        for needle in ("PRISM", "Lustrous", "Prism", "light-bearer", "LV 3 - 50%", "LV 3 - BOND 50%", "tap a card to flip", "her card is yours  -  tap to skip", "Take Name - S Prism", "? ? ?", "LOCKED", "HIDDEN", "Unknown girl", "No ability recorded.", "White, Irish pale", "White, pale", "Mixed, Black and White"):
            self.assertIn(needle, joined, needle)

if __name__ == "__main__":
    unittest.main(verbosity=2)
