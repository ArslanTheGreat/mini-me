"""Pass 60 round 10: a chosen rank filter shows the real roster count and matching header count."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_rank_filter_counts_match_roster(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = between(src, "function drawPageNow()", "-- ---------------------------------------------------------------- the reveal cinematic")
        self.assertIn('countLabel:SetAttribute("FilteredTotal", visibleTotal)', grid)
        counts = tier_counts(roster_rows())
        self.assertEqual(counts, {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertIn('head.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)', grid)
        self.assertIn("if g.rarity == tier and (tierFilter == \"ALL\" or g.rarity == tierFilter)", grid)

if __name__ == "__main__":
    unittest.main(verbosity=2)
