"""Pass 49 round 12: the ability sentence stays at 14 px and wraps in its box at 320 px."""
from __future__ import annotations
import sys, math, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, page_metrics, roster_rows


class T(unittest.TestCase):
    def test_sentence_readable_and_wraps(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        helper = src[src.index("local function descriptionMetrics("):src.index("CardArt.descriptionMetrics = descriptionMetrics")]
        self.assertIn("local size = CardArt.LINE_SIZE", helper)
        self.assertNotIn("size - 1", helper)
        self.assertNotIn("math.max(10", helper)
        page = src[src.index("function CardArt.page("):]
        self.assertIn("sentence.TextScaled = false", page)
        self.assertIn("sentence.TextSize = CardArt.LINE_SIZE", page)
        self.assertIn("sentence.TextWrapped = true", page)
        self.assertIn("sentence.TextTruncate = Enum.TextTruncate.AtEnd", page)
        page_w, page_h = page_metrics(320)
        box_w, box_h = page_w * 0.82, page_h * 0.34
        for row in roster_rows():
            char_count = len(row["ability"])
            per_line = max(1, math.floor((box_w - 16) / (size * 0.56)))
            lines = max(1, math.ceil(char_count / per_line))
            self.assertLessEqual(lines * size * 1.25, box_h - 14, row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
