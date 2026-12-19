"""Pass 62 round 10: B clears the stale hidden trail so the returning companion snaps once to her slot."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_b_clears_smoothed_on_return(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = b_handler_src(src)
        self.assertIn("cardsOn = not cardsOn", block)
        self.assertIn("if cardsOn then", block)
        self.assertIn("table.clear(smoothed)", block)
        self.assertLess(block.index("cardsOn = not cardsOn"), block.index("table.clear(smoothed)"))
        self.assertLess(block.index("table.clear(smoothed)"), block.index("applyCardVisibility()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
