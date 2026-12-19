"""Pass 56 round 03: cardart pass231 size comment matches constants."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_pass231_size_comment_matches_constants(self) -> None:
        src = read(ART)
        w = int(re.search(r"CardArt\.W\s*=\s*(\d+)", src).group(1))
        h = int(re.search(r"CardArt\.H\s*=\s*(\d+)", src).group(1))
        block = between(src, "-- pass 231: the card is", "CardArt.PICTURE")
        self.assertIn(f"{w} x {h}", block)
        self.assertNotIn("96 x 140", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
