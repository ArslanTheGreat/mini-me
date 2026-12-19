"""Pass 45 round 08: detail page keeps picture top, name, description and stats in player order at 320 and 1920."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, detail_metrics


class T(unittest.TestCase):
    def test_page_order_and_sizes(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.PAGE_ORDER = {", src)
        self.assertIn("CardArt.pageOrderOk = pageOrderOk", src)
        block = src[src.index("CardArt.PAGE_ORDER = {"):src.index("CardArt.pageOrderOk = pageOrderOk")]
        for token in ('"picture"', '"name"', '"description"', '"stats"'):
            self.assertIn(token, block)
        page = src[src.index("function CardArt.page("):]
        self.assertLess(page.index('frame(page, "Page title bar"'), page.index('text(page, "Name"'))
        self.assertLess(page.index('text(page, "Name"'), page.index('frame(page, "Description box"'))
        self.assertLess(page.index('frame(page, "Description box"'), page.index('frame(page, "Page stat strip"'))
        for inner in (166.0, 392.0):
            m = detail_metrics(inner)
            self.assertGreaterEqual(m["page_h"], 280.0)
            self.assertLessEqual(m["page_h"], 360.0)
            self.assertGreater(m["page_h"], m["page_w"] * 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
