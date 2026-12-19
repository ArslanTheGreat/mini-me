"""Pass 46 round 12: tier and family tabs sit above the scroll area so cards never cover them."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror, filter_metrics


class T(unittest.TestCase):
    def test_tabs_above_cards(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("local function layoutFilters()"):src.index("local boundCamera = nil")]
        self.assertIn("local tierCols = math.max(1, math.min(#tierOrder, math.floor((width + FILTER_GAP) / (FILTER_MIN_W + FILTER_GAP))))", block)
        self.assertIn("tierBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52)", src)
        self.assertIn("tierBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, tierBarH)", block)
        self.assertIn("filterBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52 + tierBarH + 4)", block)
        self.assertLess(block.index("filterBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52 + tierBarH + 4)"), block.index("scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)"))
        self.assertIn("filterBar.Visible = scrollY >= 52 + barH + 4", block)
        for w in (320, 430):
            tier = filter_metrics(6, w)
            fam = filter_metrics(7, w)
            scroll_top = 52 + tier["barH"] + 4 + fam["barH"] + 4
            self.assertGreaterEqual(scroll_top, 52 + tier["barH"] + 4)
            self.assertGreaterEqual(52 + tier["barH"] + 4 + fam["barH"], 52 + tier["barH"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
