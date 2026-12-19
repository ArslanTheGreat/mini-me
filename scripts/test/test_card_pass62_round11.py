"""Pass 62 round 11: redraw enforces the single card set after any rebuild."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_redraw_enforces_once(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = redraw_src(src)
        self.assertIn("if key ~= lastParty or #cards ~= valid or #cards == 0 then", block)
        self.assertIn("rebuildCards()", block)
        self.assertIn("enforceSingleCards()", block)
        self.assertIn("refreshCardArt()", block)
        self.assertLess(block.index("rebuildCards()"), block.index("enforceSingleCards()"))
        self.assertLess(block.index("enforceSingleCards()"), block.index("refreshCardArt()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
