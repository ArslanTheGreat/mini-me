"""Pass 54 round 09: all plaza spots have walkable ground within 14 studs."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_plaza_walkable(self) -> None:
        plaza = [s for s in spots() if s["zone"] == "plaza"]
        self.assertEqual(len(plaza), 7)
        for s in plaza:
            self.assertTrue(on_floor(s), s["id"])
            self.assertTrue(walkable(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
