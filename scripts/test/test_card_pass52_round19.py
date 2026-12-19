"""Pass 52 round 19: the longest zone hint fits the locked detail sentence box at 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, page_src, zone_hints, text_width, detail_sentence_ok
from card_pass49_pin import page_metrics


class T(unittest.TestCase):
    def test_detail_zone_hint_fits_320(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        page = page_src(art)
        self.assertIn('local sentenceBox = frame(page, "Description box", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.88, 0.38)', art)
        self.assertIn("facts.TextSize = CardArt.LINE_SIZE", page)
        page_w, _ = page_metrics(320)
        box_w = page_w * 0.88
        for hint in zone_hints().values():
            self.assertLessEqual(text_width(hint, 14), box_w - 8, hint)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
