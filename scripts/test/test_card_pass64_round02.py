"""Target 1 each of the 43 card faces keeps the full title on screen."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_all_43_full_card_title(self) -> None:
        src = read(ART)
        doc = report_text(self)
        draw = between(src, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        self.assertIn("heroName.TextTruncate = Enum.TextTruncate.None", draw)
        self.assertIn("heroName.Text = displayName", draw)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            name = row["name"]
            lines = wrap_lines(name, 84.0, 13, True)
            self.assertLessEqual(len(lines), 2, name)
            self.assertLessEqual(len(lines) * 13 * 1.2, 32.0, name)
            self.assertLessEqual(text_width("CARD - " + name, 12, True), detail_title_width(280) + 0.5, name)
            self.assertNotIn("...", name)
        girls = report_girls(doc)
        self.assertEqual(set(girls), {r["id"] for r in rows})
        for row in rows:
            self.assertIn(row["name"], girls[row["id"]])
            self.assertIn("card OK", girls[row["id"]])

if __name__ == "__main__":
    unittest.main(verbosity=2)
