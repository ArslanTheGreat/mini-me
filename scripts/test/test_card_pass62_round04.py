"""Pass 62 round 04: the ALL and rank labels are recomputed from the real roster by one helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_refresh_tier_counts_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local function refreshTierCounts()", src)
        block = refresh_tier_src(src)
        for token in ("local function refreshTierCounts()", "local total = #Roster.all", "for _, row in ipairs(Roster.all) do", 'if row.rarity == name then', 'string.format("ALL %d", total)', 'string.format("%s %d", string.upper(name), count)', 'button:SetAttribute("RosterCount", count)', 'button:SetAttribute("RosterTotal", total)'):
            self.assertIn(token, block, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
