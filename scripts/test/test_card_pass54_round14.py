"""Pass 54 round 14: no crowded spots within two studs and slots stay at least 4.9 studs apart."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_not_crowded(self) -> None:
        all_spots = spots()
        for i, a in enumerate(all_spots):
            for b in all_spots[i + 1:]:
                self.assertGreaterEqual(((a["x"] - b["x"]) ** 2 + (a["z"] - b["z"]) ** 2) ** 0.5, 4.9, a["id"] + "/" + b["id"])
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
