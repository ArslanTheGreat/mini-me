"""Pass 51 round 18: family filter buttons show their roster counts and fit at 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, count_families, roster_rows, family_counts, text_width, filter_metrics


class T(unittest.TestCase):
    def test_family_filter_counts(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = count_families(src)
        for token in (
            "local familyTotal = 0",
            "for _, row in ipairs(Roster.all) do",
            "if row.family == name then",
            'label = string.format("%s %d", label, familyTotal)',
        ):
            self.assertIn(token, fn, token)
        counts = family_counts(roster_rows())
        self.assertEqual(counts, {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})
        self.assertEqual(sum(counts.values()), 43)
        m = filter_metrics(7, 320)
        self.assertEqual(m["cellW"], 69)
        for fam, n in counts.items():
            label = f"{fam.upper()} {n}"
            self.assertLessEqual(text_width(label, 12, True), m["cellW"] - 4, label)


if __name__ == "__main__":
    unittest.main(verbosity=2)
