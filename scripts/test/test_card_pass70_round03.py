"""Target 1 zone and travel signals snap the companion and keep one copy."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_zone_travel_signals(self) -> None:
        report_text(self)
        src = comp()
        self.assertIn('workspace:GetAttributeChangedSignal("HG_Zone")', src)
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelState")', src)
        self.assertGreaterEqual(src.count("snapCompanionFollow()"), 3)
        self.assertIn("enforceSingleCards()", between(src, "local function snapCompanionFollow()", "local function rebuildCards()"))
        self.assertIn("table.clear(smoothed)", src[src.index('workspace:GetAttributeChangedSignal("HG_Zone")'):src.index("-- ---------------------------------------------------------------- the trail")])

if __name__ == "__main__":
    unittest.main(verbosity=2)
