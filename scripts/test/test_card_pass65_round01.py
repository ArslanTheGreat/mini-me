"""Target 1 checks all 29 non-mine spots for geometry, floor and head clearance."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_29_spots_geometry(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(NON_MINE), 29)
        self.assertEqual(len(GROUND), 23)
        self.assertEqual(len(TREE), 6)
        bad = geometry_bad()
        self.assertEqual(bad, [])
        spots = report_spots(doc)
        self.assertEqual(len(spots), 29)
        self.assertIn("0 inside geometry", doc)
        self.assertIn("0 under the map", doc)
        self.assertIn("0 above head height", doc)
        server = read(SERVER)
        self.assertIn("local MEET_RADIUS = 14", server)
        self.assertLess(doc.index("29 non-mine"), doc.index("### Non-mine find spots (29)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
