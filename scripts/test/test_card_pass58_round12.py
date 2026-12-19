"""Pass 58 round 12: the family chip labels match Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, ROSTER, MAP_ROSTER, read, mirror, count_families_src, roster_rows, family_counts

class T(unittest.TestCase):
    def test_family_labels_match_data(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertEqual(read(ROSTER), read(MAP_ROSTER))
        block = count_families_src(src)
        self.assertIn("local knownFamilyTotal = type(Roster.familyCounts)", block)
        self.assertIn("familyTotal = knownFamilyTotal", block)
        counts = family_counts(roster_rows())
        labels = {fam: f"{fam.upper()} {counts[fam]}" for fam in counts}
        self.assertEqual(labels, {"Ember": "EMBER 8", "Tide": "TIDE 8", "Verdant": "VERDANT 8", "Gale": "GALE 7", "Umbra": "UMBRA 5", "Radiant": "RADIANT 7"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
