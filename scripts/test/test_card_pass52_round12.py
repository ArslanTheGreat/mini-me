"""Pass 52 round 12: first-run count, tier tabs and family tabs match the 43-girl roster."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, roster_rows, tier_counts, family_counts, complete_ok


class T(unittest.TestCase):
    def test_first_run_count_and_tabs(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        rows = roster_rows()
        met = [dict(r, met=r["id"] == "mica") for r in rows]
        self.assertEqual(sum(1 for r in met if r["met"]), 1)
        self.assertEqual(len(met), 43)
        self.assertEqual(tier_counts(met), {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertEqual(family_counts(met), {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})
        for token in ("CardArt.binderSummary(visibleMet, visibleTotal)", "CardArt.binderSummary(metCount, total)"):
            self.assertIn(token, grid_src(client))
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
