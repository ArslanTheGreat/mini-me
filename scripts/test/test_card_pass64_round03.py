"""Target 1 each of the 43 detail pages opens with draw and page and full title."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_all_43_detail_open(self) -> None:
        src = read(CLIENT)
        doc = report_text(self)
        detail = between(src, "openDetail = function(target)", "function drawPageNow()")
        self.assertIn("local row = CardArt.byId[girl.id] or girl", detail)
        self.assertIn("row = CardArt.liveRow(girl, row)", detail)
        self.assertIn('detailTitle.Text = "CARD - " .. detailName', detail)
        self.assertIn("CardArt.draw(detailCard, row", detail)
        self.assertIn("CardArt.page(detailPage, row", detail)
        self.assertIn("drawPageNow()", detail)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            name = row["name"]
            self.assertLessEqual(len(name.split()), 2)
            self.assertLessEqual(text_width(name, 16, True), detail_inner_w(320) * 0.82 + 0.5, name)
        girls = report_girls(doc)
        self.assertEqual(len(girls), 43)
        for row in rows:
            self.assertIn("detail OK", girls[row["id"]])

if __name__ == "__main__":
    unittest.main(verbosity=2)
