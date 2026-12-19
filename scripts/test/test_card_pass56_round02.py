"""Pass 56 round 02: cardart pass150 min slot comment current."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_pass150_min_slot_comment_current(self) -> None:
        src = read(ART)
        head = src[:1400]
        block = between(head, "slot under", "instead of smaller")
        self.assertIn("132 x 200", block)
        self.assertNotIn("72 x 114", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
