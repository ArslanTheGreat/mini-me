"""Pass 63 round 08: both rank and family totals sum to the 43 roster rows."""
from __future__ import annotations
import sys, unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_both_totals_sum_to_43(self) -> None:
        rows = roster_rows()
        self.assertEqual(sum(Counter(r["rarity"] for r in rows).values()), 43)
        self.assertEqual(sum(Counter(r["family"] for r in rows).values()), 43)
        src = read(ROSTER)
        self.assertIn("Roster.counts[g.rarity] += 1", src)
        self.assertIn("Roster.familyCounts[g.family] += 1", src)
        doc = report_text(self)
        self.assertIn("Both rank and family totals sum to 43.", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
