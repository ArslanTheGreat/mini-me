"""Target 1 all 29 non-mine spots are reachable and clear in geometry."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_geometry_reachable_29(self) -> None:
        report_text(self)
        self.assertEqual(len(NON_MINE), 29)
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])
            self.assertTrue(walkable(s), s["id"])
            self.assertEqual(solid_hits(s["x"], s["y"], s["z"]), (), s["id"])
        for s in TREE:
            self.assertTrue(tree_on_route(s), s["id"])
            self.assertEqual(solid_hits(s["x"], s["y"], s["z"]), (), s["id"])
        self.assertEqual(geometry_bad(), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
