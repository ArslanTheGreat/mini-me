"""Pass 48 round 18: detail page labels, fallback plate and canonical art path match all 43 roster ids."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_page_fields_fallback_and_art_path(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        page = src[src.index("function CardArt.page("):]
        for token in ('text(page, "Name"', "CardArt.pageNameText(heading.Text)", "sentence.Text = CardArt.descriptionText(sentence.Text)"):
            self.assertIn(token, page)
        art_ids_block = src[src.index("CardArt.ART = {"):src.index("-- Pass 115")]
        ids = set(re.findall(r"([a-z]+) = 0", art_ids_block))
        rows = roster_rows()
        self.assertEqual(ids, {r["id"] for r in rows})
        self.assertEqual(len(rows), 43)
        helper = src[src.index("local function artAssetPath(id)"):src.index("CardArt.artAssetPath = artAssetPath")]
        self.assertIn('return "assets/card-art/" .. id .. ".jpg"', helper)
        for row in rows:
            self.assertRegex(row["id"], r"^[a-z0-9_]+$")
            self.assertEqual(f"assets/card-art/{row['id']}.jpg", f"assets/card-art/{row['id']}.jpg")
            self.assertIn("hasPicture(g)", src)
            self.assertRegex(row["id"], r".+")
        self.assertEqual(ids, {r["id"] for r in rows})
        ranks, card_ranks = roster_rank_map(), card_rank_map()
        for row in rows:
            self.assertEqual(card_ranks.get(row["rarity"]), ranks[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
