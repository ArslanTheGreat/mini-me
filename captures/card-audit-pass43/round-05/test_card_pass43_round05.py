"""Pass 43 round 05: detail metrics expose centered card X and Y inside the panel."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror, detail_metrics


class T(unittest.TestCase):
    def test_detail_metrics_card_origin(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        block = src[src.index("local function detailMetrics(viewW, viewH)"):src.index("local function clampDetailScroll")]
        self.assertIn("local cardX = math.max(0, math.floor((innerW - cardW) / 2))", block)
        self.assertIn("local cardY = DETAIL_PAD", block)
        self.assertIn("cardX = cardX,", block)
        self.assertIn("cardY = cardY,", block)
        for view_w, view_h in ((320, 480), (1920, 1080)):
            m = detail_metrics(view_w, view_h)
            self.assertGreaterEqual(m["cardX"], 0)
            self.assertLessEqual(m["cardX"] + m["cardW"], m["innerW"])
            self.assertEqual(m["cardY"], 12.0)
            self.assertLess(m["cardY"] + m["cardH"], m["pageY"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
