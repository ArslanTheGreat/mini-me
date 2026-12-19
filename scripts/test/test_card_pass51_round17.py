"""Pass 51 round 17: tier filter buttons show the 2, 4, 7, 12 and 18 roster totals."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, count_tiers, roster_rows, tier_counts, text_width


class T(unittest.TestCase):
    def test_tier_filter_counts(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = count_tiers(src)
        for token in (
            "local tierTotal = 0",
            "for _, row in ipairs(Roster.all) do",
            "if row.rarity == name then",
            'label = string.format("%s %d", label, tierTotal)',
            "tierButton.TextSize = 11",
        ):
            self.assertIn(token, fn, token)
        counts = tier_counts(roster_rows())
        self.assertEqual(counts, {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        for tier, n in counts.items():
            label = f"{tier.upper()} {n}"
            self.assertLessEqual(text_width(label, 11, True), 69 - 4, label)


if __name__ == "__main__":
    unittest.main(verbosity=2)
