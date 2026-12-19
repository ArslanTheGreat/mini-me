"""Card audit pass 42 round 05: detail metrics fit the card and page at 320 and 1920 and expose maxScroll."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read, detail_metrics


class T(unittest.TestCase):
    def test_detail_metrics_both_widths_and_max_scroll_field(self) -> None:
        src = read(CARDS)
        block = src[src.index("local function detailMetrics(viewW, viewH)"):src.index("layoutDetail = function()")]
        self.assertIn("local maxCardW = math.max(CardArt.W, math.min(DETAIL_CARD_MAX, innerW))", block)
        self.assertIn("cardW = math.clamp(cardW, CardArt.W, maxCardW)", block)
        self.assertIn("local maxScroll = math.max(0, contentH - (panelH - DETAIL_HEADER_H))", block)
        self.assertIn("maxScroll = maxScroll,", block)
        self.assertLess(block.index("local cardW = math.clamp(math.floor(innerW * 0.62), CardArt.W, DETAIL_CARD_MAX)"),
                        block.index("cardW = math.clamp(cardW, CardArt.W, maxCardW)"))
        expected = {
            (320, 480): {"panelW": 296, "panelH": 456, "innerW": 268, "cardW": 166, "cardH": 252, "pageH": 280, "pageY": 272, "contentH": 564, "maxScroll": 144},
            (1920, 1080): {"panelW": 420, "panelH": 700, "innerW": 392, "cardW": 243, "cardH": 368, "pageH": 333, "pageY": 388, "contentH": 733, "maxScroll": 69},
        }
        for (view_w, view_h), rows in expected.items():
            m = detail_metrics(src, view_w, view_h)
            with self.subTest(view=view_w, height=view_h):
                for key, value in rows.items():
                    self.assertAlmostEqual(m[key], value, places=2, msg=key)
                self.assertLessEqual(m["cardW"], m["innerW"])
                self.assertLessEqual(m["pageY"] + m["pageH"] + m["pad"], m["contentH"] + 0.01)
                self.assertAlmostEqual(m["maxScroll"], max(0.0, m["contentH"] - (m["panelH"] - m["header"])), places=2)
                self.assertGreater(m["maxScroll"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
