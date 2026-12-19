"""Pass 43 round 07: detail metrics cap card width at 320 and 1920 with a maxCardW guard."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror, detail_metrics


class T(unittest.TestCase):
    def test_detail_metrics_widths(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        metrics = src[src.index("local function detailMetrics(viewW, viewH)"):src.index("local function clampDetailScroll")]
        self.assertIn("maxCardW = maxCardW,", metrics)
        self.assertIn("cardW = math.clamp(cardW, CardArt.W, maxCardW)", metrics)
        expected = {320: (166, 252), 1920: (243, 368)}
        for view_w, view_h in ((320, 480), (720, 1280), (1024, 768), (1920, 1080), (2560, 1440)):
            m = detail_metrics(view_w, view_h)
            self.assertLessEqual(m["cardW"], m["maxCardW"])
            self.assertLessEqual(m["maxCardW"], 260.0)
            self.assertGreaterEqual(m["cardW"], 132.0)
            if view_w in expected:
                self.assertEqual((int(m["cardW"]), int(m["cardH"])), expected[view_w])


if __name__ == "__main__":
    unittest.main(verbosity=2)
