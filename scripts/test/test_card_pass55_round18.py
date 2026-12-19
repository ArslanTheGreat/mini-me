"""Pass 55 round 18: truth parts cannot touch event."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *


class T(unittest.TestCase):
    def test_truth_parts_cannot_touch_event(self) -> None:
        src = read(SERVER)
        s = read(TRUTH)
        self.assertIn('step.CanTouch = false', s)
        self.assertIn('plinth.CanTouch = false', s)
        self.assertIn('gem.CanTouch = false', s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
