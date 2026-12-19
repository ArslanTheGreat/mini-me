"""Pass 54 round 13: all 43 find spots are unique and above-ground spots sit on the floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_unique_spots(self) -> None:
        all_spots = spots()
        self.assertEqual(len(all_spots), 43)
        keys = {(round(s["x"], 2), round(s["y"], 2), round(s["z"], 2)) for s in all_spots}
        self.assertEqual(len(keys), 43)
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
