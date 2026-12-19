"""Pass 56 round 01: cardart header current face and window."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_header_current_face_and_window(self) -> None:
        src = read(ART)
        head = src[:1400]
        self.assertIn("132 x 200", head)
        self.assertIn("84 x 50 at 6, 40", head)
        self.assertIn("HERO", head)
        self.assertIn("DATA", head)
        self.assertNotIn("72 x 114", head)
        self.assertNotIn("60 x 56 art window at 6, 6", head)


if __name__ == "__main__":
    unittest.main(verbosity=2)
