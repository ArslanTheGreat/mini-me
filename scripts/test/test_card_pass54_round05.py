"""Pass 54 round 05: all 29 above-ground spots are inside their hinted zone bounds and on the floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_zone_bounds_and_height(self) -> None:
        self.assertEqual(len(ABOVE), 29)
        for s in ABOVE:
            self.assertTrue(in_zone(s), s["id"])
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
