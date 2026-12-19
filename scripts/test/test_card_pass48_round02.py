"""Pass 48 round 02: every one of the 43 girls shows her Roster.rank on the card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_all_43_rows_rank(self) -> None:
        mirror(self, ART, MAP_ART)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        roster = roster_rank_map()
        card = card_rank_map()
        bad = []
        for row in rows:
            expected = roster[row["rarity"]]
            shown = card.get(row["rarity"], "?")
            if shown != expected:
                bad.append((row["id"], row["rarity"], shown, expected))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
