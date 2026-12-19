"""Pass 54 round 11: every above-ground spot has walkable ground within 14 studs, tree stops on route surfaces."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_all_above_walkable(self) -> None:
        self.assertEqual(len(ABOVE), 29)
        for s in TREE:
            self.assertTrue(tree_on_route(s), s["id"])
        for s in GROUND:
            self.assertTrue(walkable(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
