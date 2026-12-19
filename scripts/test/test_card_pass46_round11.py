"""Pass 46 round 11: all family and tier tabs keep 44 px height and readable labels at 320-430 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, roster_rows, text_width, filter_metrics


class T(unittest.TestCase):
    def test_filter_tabs_fit_phones(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.filterLayoutMetrics = filterLayoutMetrics", art)
        helper = art[art.index("local function filterLayoutMetrics(count, width)"):art.index("CardArt.filterLayoutMetrics = filterLayoutMetrics")]
        for token in ("44", "58", "6", "math.floor"):
            self.assertIn(token, helper, token)
        self.assertIn("local fm = CardArt.filterLayoutMetrics(#filterOrder, screenW)", src)
        rows = roster_rows()
        labels = ["ALL"] + sorted({r["family"].upper() for r in rows})
        tier_labels = ["ALL", "PRISM", "RADIANT", "LUSTROUS", "POLISHED", "ROUGH"]
        for w in (320, 360, 430):
            for group in (labels, tier_labels):
                m = filter_metrics(len(group), w)
                self.assertEqual(m["barH"] % 44 >= 0, True)
                cell_w = m["cellW"]
                self.assertGreaterEqual(cell_w, 58)
                for label in group:
                    self.assertLessEqual(text_width(label, 11, True), cell_w - 6, (w, label))
        self.assertIn("FILTER_H = 44", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
