"""Card Audit Pass 80 round 09: summary block work now and can wait lists keep the old labels and add the new open ones."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round09(self) -> None:
        s = summary()
        self.assertIn("**Block work now (12):** CURVE, GRIP, PRINTS, BUILD, MINE-HIT, MINE-DRAG, MINE-RESET, SYNC, TOAST, SAVE, TALK, GEMKIN", s)
        self.assertIn("**Can wait (8):** ART, SPACING, AWARD, SHAPE, TEXT-CASE, TEXT-BOND, TEXT-HINT, TEXT-HERIT", s)

if __name__ == "__main__":
    unittest.main(verbosity=2)
