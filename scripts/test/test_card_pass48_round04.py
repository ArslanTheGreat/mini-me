"""Pass 48 round 04: the detail page rank letter matches the girl's roster rank."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_page_rank_letter(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        page = src[src.index("function CardArt.page("):]
        self.assertIn('local pageRankText = text(pageRank, "Rank letter"', page)
        self.assertIn("Enum.Font.BuilderSansExtraBold, rank.colour, rank.rank)", page)
        card = card_rank_map()
        roster = roster_rank_map()
        for row in roster_rows():
            self.assertEqual(card.get(row["rarity"]), roster[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
