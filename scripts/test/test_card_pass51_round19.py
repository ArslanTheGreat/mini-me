"""Pass 51 round 19: tier and family filter counts stay full-roster totals when some girls are not met."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, count_tiers, count_families, roster_rows, tier_counts, family_counts


class T(unittest.TestCase):
    def test_filter_counts_full_roster(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tier_fn = count_tiers(src)
        fam_fn = count_families(src)
        self.assertIn("for _, row in ipairs(Roster.all) do", tier_fn)
        self.assertIn("for _, row in ipairs(Roster.all) do", fam_fn)
        self.assertNotIn("row.met", tier_fn)
        self.assertNotIn("row.met", fam_fn)
        grid = grid_src(src)
        self.assertIn("local owned, ofTier = 0, 0", grid)
        self.assertIn('countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)', grid)
        rows = roster_rows()
        half = {r["id"] for r in rows[:20]}
        met_rows = [dict(r, met=r["id"] in half) for r in rows]
        self.assertEqual(sum(1 for r in met_rows if r["met"]), 20)
        self.assertEqual(tier_counts(met_rows), {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertEqual(family_counts(met_rows), {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})


if __name__ == "__main__":
    unittest.main(verbosity=2)
