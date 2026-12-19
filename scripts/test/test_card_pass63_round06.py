"""Pass 63 round 06: rank totals add to 43 and match the report."""
from __future__ import annotations
import sys, unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_rank_counts(self) -> None:
        ranks = Counter(r["rarity"] for r in roster_rows())
        self.assertEqual(ranks, {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        doc = report_text(self)
        self.assertIn("Ranks: Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18 (sum 43).", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
