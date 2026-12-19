"""Pass 49 round 13: every detail label uses the 14 px line size and fixed, non-scaled text."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size


class T(unittest.TestCase):
    def test_detail_labels_fixed_size(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        page = src[src.index("function CardArt.page("):]
        for token in (
            "heading.TextScaled = false",
            "pillText.TextScaled = false",
            "pillText.TextSize = CardArt.LINE_SIZE",
            "pageRankText.TextScaled = false",
            "pageRankText.TextSize = CardArt.LINE_SIZE",
            "sentence.TextScaled = false",
            "sentence.TextSize = CardArt.LINE_SIZE",
            "bondLine.TextScaled = false",
            "bondLine.TextSize = CardArt.LINE_SIZE",
            "heritageLine.TextScaled = false",
            "heritageLine.TextSize = CardArt.LINE_SIZE",
            "facts.TextScaled = false",
            "facts.TextSize = CardArt.LINE_SIZE",
        ):
            self.assertIn(token, page, token)
        self.assertIn("heading.TextSize = 16", page)
        self.assertEqual(src.count("TextScaled = true"), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
