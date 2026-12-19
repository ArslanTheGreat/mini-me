"""Pass 63 round 07: family totals add to 43 and match the report."""
from __future__ import annotations
import sys, unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_family_counts(self) -> None:
        families = Counter(r["family"] for r in roster_rows())
        self.assertEqual(families, {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})
        doc = report_text(self)
        self.assertIn("Families: Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7 (sum 43).", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
