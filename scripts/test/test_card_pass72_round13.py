"""Target 4 card page Collection is a direct overlay guard so world cards never poke through it."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_card_page_overlay_guard(self) -> None:
        doc = report_text(self)
        src = comp()
        block = between(src, "local function overlayOpen(): boolean", "local function revealOverlayOpen()")
        self.assertIn('shown("GirlCards", "Collection")', block)
        self.assertIn('safeShown("GirlCards", "Collection")', block)
        self.assertIn('safeShown("HG_TalkScreen", "HG_TalkBox")', block)
        self.assertIn("return cardsOn and not overlayOpen()", src)
        self.assertIn("Target 4", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
