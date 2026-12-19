"""Pass 54 round 04: all 23 ground spots sit on the real map floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_ground_spots_on_floor(self) -> None:
        self.assertEqual(len(GROUND), 23)
        for s in GROUND:
            floor = floor_at(s["x"], s["z"])
            self.assertIsNotNone(floor, s["id"])
            self.assertAlmostEqual(s["y"], floor, delta=0.25, msg=s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
