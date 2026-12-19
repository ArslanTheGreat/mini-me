"""Pass 49 round 19: 3-digit level and 100% bond fit the detail bond line at 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, text_width, page_metrics


class T(unittest.TestCase):
    def test_detail_numbers_grow_safely(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        page = src[src.index("function CardArt.page("):]
        self.assertIn('string.format("LV %d - BOND %d%%", level, bondPercent)', page)
        page_w, page_h = page_metrics(320)
        for label in ("LV 9 - BOND 100%", "LV 100 - BOND 100%", "LV 999 - BOND 100%"):
            self.assertLessEqual(text_width(label, size, True), page_w * 0.82 + 0.5, label)
        self.assertGreaterEqual(0.051 * page_h, size)
        self.assertGreaterEqual(0.052 * page_h, size)


if __name__ == "__main__":
    unittest.main(verbosity=2)
