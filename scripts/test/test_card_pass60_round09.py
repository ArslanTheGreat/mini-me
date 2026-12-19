"""Pass 60 round 09: drawPageNow exposes the visible filtered met and total counts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_filtered_count_attributes(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = between(src, "function drawPageNow()", "-- ---------------------------------------------------------------- the reveal cinematic")
        for token in ('countLabel:SetAttribute("FilteredMet", visibleMet)', 'countLabel:SetAttribute("FilteredTotal", visibleTotal)', 'countLabel:SetAttribute("TierFilter", tierFilter)', 'countLabel:SetAttribute("FamilyFilter", familyFilter)'):
            self.assertIn(token, grid, token)
        self.assertLess(grid.index("local visibleMet, visibleTotal = 0, 0"), grid.index('countLabel:SetAttribute("FilteredTotal", visibleTotal)'))

if __name__ == "__main__":
    unittest.main(verbosity=2)
