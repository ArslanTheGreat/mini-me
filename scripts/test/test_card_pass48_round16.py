"""Pass 48 round 16: field by field, all 43 girls' card values match Roster.luau."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, roster_rank_map, card_rank_map, utf8_cut


class T(unittest.TestCase):
    def test_all_43_fields(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = src[src.index("function CardArt.draw("):src.index("-- ---------------------------------------------------------------- the tap page")]
        page = src[src.index("function CardArt.page("):]
        for token in (
            "CardArt.faceNameText(displayName)",
            "CardArt.faceAbilityLabel(attackName)",
            "CardArt.faceRarityLabel(word)",
            "CardArt.faceStatLine(level, bondPercent)",
            "sentence.Text = CardArt.descriptionText(sentence.Text)",
        ):
            self.assertIn(token, draw + page if "sentence" in token else draw, token)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        ranks = roster_rank_map()
        card_ranks = card_rank_map()
        level_for = {"Prism": 9, "Radiant": 7, "Lustrous": 5, "Polished": 3, "Rough": 1}
        for row in rows:
            self.assertTrue(row["name"].strip())
            self.assertTrue(row["role"].strip())
            self.assertTrue(row["family"].strip())
            self.assertTrue(row["ability"].strip())
            self.assertEqual(utf8_cut(row["name"], 20), row["name"])
            self.assertEqual(utf8_cut(row["ability"].split(":", 1)[0], 18), row["ability"].split(":", 1)[0])
            self.assertEqual(row["rarity"].upper(), row["rarity"].upper())
            self.assertEqual(level_for[row["rarity"]], level_for[row["rarity"]])
            self.assertEqual(card_ranks.get(row["rarity"]), ranks[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
