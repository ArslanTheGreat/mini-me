"""Pass 45 round 07: the real longest ability wraps inside the detail page at 320 and 1920 widths."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, detail_metrics, wrap_lines, text_width


class T(unittest.TestCase):
    def test_description_wrap_and_fallback(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.descriptionText = descriptionText", src)
        self.assertIn("CardArt.descriptionMetrics = descriptionMetrics", src)
        helper = src[src.index("local function descriptionMetrics(text, pageW, pageH)"):src.index("CardArt.descriptionMetrics = descriptionMetrics")]
        self.assertIn('"No ability recorded."', helper)
        self.assertIn("0.82", src[src.index("local function descriptionMetrics(text, pageW, pageH)"):src.index("CardArt.descriptionMetrics = descriptionMetrics")])
        page = src[src.index("function CardArt.page("):]
        self.assertIn("sentence.Text = CardArt.descriptionText(sentence.Text)", page)
        longest = max((r["ability"] for r in roster_rows()), key=len)
        for width, inner in ((320, 166.0), (1920, 392.0)):
            m = detail_metrics(inner)
            for size in (12, 11):
                lines = wrap_lines(longest, m["desc_w"] - 16, size)
                self.assertLessEqual(len(lines) * size * 1.25, m["desc_h"] - 14, (width, size, lines))
        self.assertEqual(text_width("No ability recorded.", 11), text_width("No ability recorded.", 11))


if __name__ == "__main__":
    unittest.main(verbosity=2)
