"""Pass 48 round 03: the card face Rank attribute matches the girl's roster rank."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_face_rank_attribute_and_badge(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn('root:SetAttribute("Rank", rank.rank)', src)
        self.assertIn('local rankBadge = line(root, "Rank", CardArt.RANK_BADGE.x, CardArt.RANK_BADGE.y, CardArt.RANK_BADGE.w, CardArt.RANK_BADGE.h,', src)
        card = card_rank_map()
        roster = roster_rank_map()
        for row in roster_rows():
            self.assertEqual(card.get(row["rarity"]), roster[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
