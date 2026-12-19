"""Pass 48 round 05: server state rank and card rank agree with Roster.luau for all 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, SERVER, MAP_SERVER, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_server_and_card_rank(self) -> None:
        mirror(self, ART, MAP_ART)
        server = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("rank = g.rank,", server)
        card = card_rank_map()
        roster = roster_rank_map()
        for row in roster_rows():
            self.assertEqual(card.get(row["rarity"]), roster[row["rarity"]], row["id"])
        self.assertEqual(len({r["id"] for r in roster_rows()}), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
