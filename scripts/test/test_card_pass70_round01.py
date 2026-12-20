"""Target 1 travel/zone snap helper exists and clears stale trail."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_zone_snap_helper(self) -> None:
        doc = report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local ZONE_SNAP_DISTANCE = 48", src)
        self.assertIn("local function snapCompanionFollow()", src)
        block = between(src, "local function snapCompanionFollow()", "local function rebuildCards()")
        self.assertIn("table.clear(smoothed)", block)
        self.assertIn("enforceSingleCards()", block)
        self.assertIn("ZONE_SNAP_DISTANCE", src)
        self.assertIn("Target 1", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
