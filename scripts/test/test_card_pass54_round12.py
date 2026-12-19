"""Pass 54 round 12: tree stops sit on the real Great Tree route surfaces at sensible heights."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_tree_surfaces_and_ground(self) -> None:
        self.assertEqual(len(TREE), 6)
        for s in TREE:
            self.assertTrue(tree_on_route(s), s["id"])
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
