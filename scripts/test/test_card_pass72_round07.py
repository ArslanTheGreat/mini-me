"""Target 2 death zone and respawn zone signals clear trail and snap without walking back."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_zone_change_respawn_no_walk_back(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        self.assertIn("snapCompanionFollow()", loop)
        self.assertIn("if lastRootPos and (rootPos - lastRootPos).Magnitude > ZONE_SNAP_DISTANCE then", loop)
        self.assertIn("HG_Zone", src)
        self.assertIn("local function snapCompanionFollow()", src)
        block = between(src, "local function snapCompanionFollow()", "local function rebuildCards()")
        self.assertIn("table.clear(smoothed)", block)
        self.assertIn("enforceSingleCards()", block)
        self.assertIn("now = target", loop)

if __name__ == "__main__":
    unittest.main(verbosity=2)
