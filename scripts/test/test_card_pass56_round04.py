"""Pass 56 round 04: cardart draw design size comment matches constants."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_draw_design_size_comment_matches_constants(self) -> None:
        src = read(ART)
        w = re.search(r"CardArt\.W\s*=\s*(\d+)", src).group(1)
        h = re.search(r"CardArt\.H\s*=\s*(\d+)", src).group(1)
        block = between(src, "-- the design is", "local scale = Instance.new(\"UIScale\")")
        self.assertIn(f"{w} x {h}", block)
        self.assertNotIn("72 x 114", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
