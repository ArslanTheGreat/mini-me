"""Target 2 tap page fallback shows family and rank colour for all 43 rows."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_page_fallback_family_rank(self) -> None:
        art = read(ART)
        doc = report_text(self)
        page = art[art.index("function CardArt.page("):]
        self.assertIn('local facts = text(page, "Facts", { x = 0.09, y = 0.765, w = 0.82, h = 0.08 }, Enum.Font.BuilderSans, rank.colour,', page)
        self.assertIn('string.format("%s  -  %s  -  %s", familyText, roleText, rarityLabel)', page)
        self.assertIn('pageRankText.Text = "?"', page)
        self.assertIn('local pageRankEdge = Instance.new("UIStroke")', page)
        self.assertIn("pageRankEdge.Color = rank.colour", page)
        rows = roster_rows()
        girls = report_girls(doc)
        for row in rows:
            self.assertIn(row["family"], girls[row["id"]])
            self.assertIn("page OK", girls[row["id"]])
        self.assertIn("facts line", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
