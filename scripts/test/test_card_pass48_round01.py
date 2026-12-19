"""Pass 48 round 01: the card RANK letters match Roster.rank for all five tiers."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_card_rank_matches_roster_rank(self) -> None:
        mirror(self, ART, MAP_ART)
        roster = roster_rank_map()
        card = card_rank_map()
        self.assertEqual(set(roster), {"Prism", "Radiant", "Lustrous", "Polished", "Rough"})
        self.assertEqual(roster, {"Prism": "S", "Radiant": "A", "Lustrous": "B", "Polished": "C", "Rough": "D"})
        self.assertEqual(card, roster)


if __name__ == "__main__":
    unittest.main(verbosity=2)
