"""Pass 48 round 14: detail page name cuts by UTF-8 character and all 43 names stay whole."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, utf8_cut


class T(unittest.TestCase):
    def test_page_name_utf8_safe(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        helper = src[src.index("local function pageNameText(value)"):src.index("CardArt.pageNameText = pageNameText")]
        self.assertIn("CardArt.fitFaceText(clean, 26, 219, 16, Enum.Font.BuilderSansBold)", helper)
        self.assertNotIn("string.sub(clean", helper)
        self.assertNotIn("#clean > 26", helper)
        for row in roster_rows():
            self.assertEqual(utf8_cut(row["name"], 26), row["name"], row["id"])
        self.assertEqual(utf8_cut("Élodie D'Arc -  Vane", 26), "Élodie D'Arc -  Vane")


if __name__ == "__main__":
    unittest.main(verbosity=2)
