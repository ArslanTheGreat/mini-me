"""Target 4 opening or closing the card page clears the trail so cards return clean."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_overlay_transition_clean(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        self.assertIn("local lastOverlay = false", src)
        self.assertIn("local overlay = overlayOpen()", loop)
        self.assertIn("if overlay ~= lastOverlay then", loop)
        self.assertIn("lastOverlay = overlay", loop)
        seg = loop[loop.index("if overlay ~= lastOverlay then"):loop.index("local show = cardsOn")]
        self.assertIn("table.clear(smoothed)", seg)
        self.assertIn("local function applyCardVisibility()", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
