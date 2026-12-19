"""Pass 60 round 12: the B key guard allows a reveal toggle but still blocks other overlays."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_b_guard_reveal_only(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = b_handler_src(src)
        guard = "if overlayOpen() and not revealOverlayOpen() then\n\t\t\treturn\n\t\tend"
        self.assertIn(guard, block)
        self.assertIn("cardsOn = not cardsOn", block)
        self.assertLess(block.index(guard), block.index("cardsOn = not cardsOn"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
