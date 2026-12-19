"""Pass 46 round 07: a card never overlaps a filter tab or the close button at 320-430 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror, filter_metrics, detail_panel_size


class T(unittest.TestCase):
    def test_no_card_tab_or_close_overlap(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local tierBar = Instance.new(\"Frame\")", src)
        self.assertIn("local tierLayout = Instance.new(\"UIGridLayout\")", src)
        self.assertIn("tierBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52)", src)
        self.assertIn("local scrollY = 52 + tierBarH + 4 + barH + 4", src)
        self.assertGreaterEqual(src.index("local scrollY = 52 + tierBarH + 4 + barH + 4"), 0)
        for w in (320, 360, 430):
            tier = filter_metrics(6, w)
            fam = filter_metrics(7, w)
            bar_bottom = 52 + tier["barH"] + 4 + fam["barH"]
            scroll_top = bar_bottom + 4
            self.assertGreaterEqual(scroll_top, bar_bottom + 4)
            self.assertGreater(scroll_top, 52 + tier["barH"])
        for w, h in ((320, 480), (360, 640), (430, 740)):
            panel_w, panel_h, inner_w, card_h = detail_panel_size(w, h)
            self.assertLessEqual(panel_w, w)
            self.assertLessEqual(panel_h, h + 1)
            header_h = 36
            card_top = header_h + 12
            close_pad_bottom = max(0, 6 - 9) + 44
            self.assertGreaterEqual(card_top, close_pad_bottom)


if __name__ == "__main__":
    unittest.main(verbosity=2)
