"""Pass 54 round 07: no above-ground spot is inside a solid prop or floating."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_no_solid_or_float(self) -> None:
        for s in GROUND:
            self.assertFalse(solid_hits(s["x"], s["y"], s["z"]), s["id"])
            self.assertTrue(on_floor(s), s["id"])
        for s in TREE:
            self.assertTrue(tree_on_route(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
