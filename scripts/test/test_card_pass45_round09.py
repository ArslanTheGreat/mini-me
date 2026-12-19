"""Pass 45 round 09: the real longest detail name stays whole in the title bar and heading at 320."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, detail_metrics, text_width


class T(unittest.TestCase):
    def test_page_name_real_longest(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.pageNameText = pageNameText", src)
        helper = src[src.index("local function pageNameText(value)"):src.index("CardArt.pageNameText = pageNameText")]
        self.assertIn('faceSafeField(value, "Unknown girl")', helper)
        self.assertIn('return "Unknown girl"', helper)
        page = src[src.index("function CardArt.page("):]
        self.assertIn("heading.Text = CardArt.pageNameText(heading.Text)", page)
        rows = roster_rows()
        longest = max((r["name"] for r in rows), key=len)
        self.assertEqual(longest, "Rook Halloway")
        for inner in (166.0, 392.0):
            m = detail_metrics(inner)
            self.assertLessEqual(text_width(longest, 16, True), m["page_w"] * 0.82, inner)
            self.assertLessEqual(text_width("CARD - " + longest, 12, True), m["inner_w"] - 36, inner)


if __name__ == "__main__":
    unittest.main(verbosity=2)
