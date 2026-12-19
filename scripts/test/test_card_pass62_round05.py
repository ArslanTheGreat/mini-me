"""Pass 62 round 05: ALL 43 and every rank count match the real roster and fit the 69 px rank cell."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_roster_counts_and_cells(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        counts = {t: sum(1 for r in rows if r["rarity"] == t) for t in ("Prism", "Radiant", "Lustrous", "Polished", "Rough")}
        self.assertEqual(counts, {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertEqual(sum(counts.values()), 43)
        labels = ["ALL 43"] + [f"{t.upper()} {counts[t]}" for t in counts]
        for w in (PHONE_W, PHONE_WIDE):
            m = filter_metrics(6, w)
            for label in labels:
                self.assertLessEqual(text_width(label, 11, True), m["cellW"] - 4, (w, label))
        self.assertIn("local function refreshTierCounts()", src)
        block = refresh_tier_src(src)
        self.assertIn("local total = #Roster.all", block)
        self.assertNotIn("tierFilter", block)
        self.assertNotIn("familyFilter", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
