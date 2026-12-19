"""Pass 44 round 08: detailMetrics returns the sanitized viewport it laid out for."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror
from card_pass43_pin import detail_metrics


class T(unittest.TestCase):
    def test_metrics_return_viewports(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        metrics = src[src.index("local function detailMetrics(viewW, viewH)"):src.index("local function clampDetailScroll")]
        self.assertIn("viewW = viewW,", metrics)
        self.assertIn("viewH = viewH,", metrics)
        self.assertLess(metrics.index("viewW, viewH = finiteViewport(viewW, viewH)"), metrics.index("return {\n\t\tviewW = viewW,"))
        for view_w, view_h, card in ((320, 480, (166, 252)), (1920, 1080, (243, 368))):
            m = detail_metrics(view_w, view_h)
            self.assertEqual((int(m["cardW"]), int(m["cardH"])), card)
            self.assertEqual(m["cardX"] + m["cardW"] <= m["innerW"], True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
