"""Pass 62 round 02: every one of the 43 title and detail-line names fits at 280 and 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_all_43_titles_and_detail_lines(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.PHONE_MIN_W = 280", src)
        self.assertIn("heroName.TextSize = CardArt.NAME_FALLBACK", src)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for w in (PHONE_W, PHONE_WIDE):
            title_w = detail_title_width(w)
            inner_w = detail_inner_w(w)
            heading_w = inner_w * 0.82
            for row in rows:
                name = row["name"]
                lines = wrap_lines(name, 84.0, 13, True)
                self.assertLessEqual(len(lines), 2, (w, name))
                self.assertLessEqual(len(lines) * 13 * 1.2, 32.0, (w, name))
                for word in name.split():
                    self.assertLessEqual(text_width(word, 13, True), 84.0, (w, name))
                self.assertLessEqual(text_width("CARD - " + name, 12, True), title_w + 0.5, (w, name))
                self.assertLessEqual(text_width(name, 16, True), heading_w + 0.5, (w, name))

if __name__ == "__main__":
    unittest.main(verbosity=2)
