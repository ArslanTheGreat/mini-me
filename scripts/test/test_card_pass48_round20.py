"""Pass 48 round 20: pass 45-47 hard-coded pins agree with Roster.luau, and card rank matches the roster."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, TESTS, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_old_pins_match_roster(self) -> None:
        mirror(self, ART, MAP_ART)
        rows = roster_rows()
        longest_name = max((r["name"] for r in rows), key=len)
        self.assertEqual(longest_name, "Rook Halloway")
        self.assertIn('self.assertEqual(names[0], "Rook Halloway")', read(TESTS / "test_card_pass45_round02.py"))
        self.assertIn('self.assertEqual(longest, "Rook Halloway")', read(TESTS / "test_card_pass45_round09.py"))
        self.assertEqual(longest_name, max((r["name"] for r in rows), key=len))
        max_level = max({"Prism": 9, "Radiant": 7, "Lustrous": 5, "Polished": 3, "Rough": 1}[r["rarity"]] for r in rows)
        self.assertEqual(max_level, 9)
        self.assertIn('"LV 9 - BOND 100%"', read(TESTS / "test_card_pass45_round03.py"))
        bad_cases = read(TESTS / "test_card_pass46_round14.py")
        for wrong in ("Mica", "SABLE", "../mica", "mica.jpg", "mica/path"):
            self.assertIn(f'"{wrong}"', bad_cases)
        ids = {r["id"] for r in rows}
        self.assertFalse({"Mica", "SABLE"} & ids)
        ranks, card_ranks = roster_rank_map(), card_rank_map()
        for row in rows:
            self.assertEqual(card_ranks.get(row["rarity"]), ranks[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
