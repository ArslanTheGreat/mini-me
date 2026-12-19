"""Pass 58 round 10: Roster computes the six family counts from the real 43 rows."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import ROSTER, MAP_ROSTER, read, roster_rows, family_counts

class T(unittest.TestCase):
    def test_family_counts_data(self) -> None:
        src = read(ROSTER)
        self.assertEqual(src, read(MAP_ROSTER))
        self.assertIn("Roster.familyCounts = {}", src)
        self.assertIn("Roster.familyCounts[g.family] += 1", src)
        counts = family_counts(roster_rows())
        self.assertEqual(counts, {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})
        self.assertEqual(sum(counts.values()), 43)
        self.assertIn("for _, fam in ipairs(Roster.families) do", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
