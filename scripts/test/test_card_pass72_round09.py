"""Target 3 travel door hooks snap the full party of three and enforce same slots."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_travel_door_full_party(self) -> None:
        doc = report_text(self)
        src = comp()
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelAt")', src)
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelNote")', src)
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelState")', src)
        travel_at = src[src.index('player:GetAttributeChangedSignal("BETA_TravelAt")'):]
        self.assertIn("table.clear(smoothed)", travel_at)
        self.assertIn("snapCompanionFollow()", travel_at)
        block = between(src, "local function snapCompanionFollow()", "local function rebuildCards()")
        self.assertIn("enforceSingleCards()", block)
        self.assertIn("Target 3", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
