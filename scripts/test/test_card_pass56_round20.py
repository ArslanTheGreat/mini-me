"""Pass 56 round 20: cardart header footer description current."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_header_footer_description_current(self) -> None:
        src = read(ART)
        head = src[:1400]
        self.assertNotIn("footer of three rows", head)
        self.assertNotIn("rarity word at 12 px", head)
        self.assertIn("ability", head)
        self.assertIn("stat", head)


if __name__ == "__main__":
    unittest.main(verbosity=2)
