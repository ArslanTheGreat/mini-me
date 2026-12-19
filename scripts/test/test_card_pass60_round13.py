"""Pass 60 round 13: B during a reveal flips cardsOn while overlayOpen keeps cards hidden under the reveal."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_b_during_reveal_stays_hidden(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = b_handler_src(src)
        self.assertIn("cardsOn = not cardsOn", block)
        self.assertIn("local show = cardsOn and not overlayOpen()", block)
        self.assertIn("applyCardVisibility()", block)
        self.assertIn("local show = cardsOn and not overlayOpen()", src)
        self.assertIn("show = show and cardsVisible()", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
