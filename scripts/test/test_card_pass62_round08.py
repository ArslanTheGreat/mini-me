"""Pass 62 round 08: rank labels are never derived from the filtered page, only from the 43-girl roster."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_no_visible_filter_in_rank_counts(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local function refreshTierCounts()", src)
        block = refresh_tier_src(src)
        self.assertIn('string.format("ALL %d", total)', block)
        self.assertIn('button:SetAttribute("RosterCount", count)', block)
        self.assertIn('button:SetAttribute("RosterTotal", total)', block)
        self.assertNotIn("visibleMet", block)
        self.assertNotIn("visibleTotal", block)
        self.assertNotIn("state.girls", block)
        self.assertIn("local canonical = {}", src)
        self.assertEqual(len(roster_rows()), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
