"""Pass 54 round 02: plaza zone height matches the map floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_plaza_height(self) -> None:
        b = zone_bases()
        self.assertAlmostEqual(b["plaza"][1], 0.0, delta=0.25)
        plaza = [s for s in spots() if s["zone"] == "plaza"]
        self.assertEqual(len(plaza), 7)
        for s in plaza:
            floor = floor_at(s["x"], s["z"])
            self.assertIsNotNone(floor, s["id"])
            self.assertAlmostEqual(s["y"], floor, delta=0.25, msg=s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
