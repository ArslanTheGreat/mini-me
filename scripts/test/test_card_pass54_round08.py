"""Pass 54 round 08: all street spots have walkable ground within 14 studs."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_street_walkable(self) -> None:
        street = [s for s in spots() if s["zone"] == "street"]
        self.assertEqual(len(street), 11)
        for s in street:
            self.assertTrue(on_floor(s), s["id"])
            self.assertTrue(walkable(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
