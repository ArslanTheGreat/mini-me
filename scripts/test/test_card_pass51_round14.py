"""Pass 51 round 14: all 43 cards in the two-column 320 px grid scroll without clipping the last card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, grid_metrics, grid_src


class T(unittest.TestCase):
    def test_grid_43_two_column_scroll(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        m = grid_metrics(43, 320 - 24, 6)
        self.assertEqual(m["cols"], 2)
        self.assertEqual(m["rows"], 22)
        self.assertEqual(m["cellW"], 145)
        self.assertEqual(m["cellH"], 220)
        self.assertGreater(m["gridH"], 4800)
        grid = grid_src(client)
        self.assertIn("CardArt.gridMetrics(#group, gridW, HudLayout.CARD_GAP)", grid)
        self.assertIn("block.Size = UDim2.new(1, 0, 0, 26 + gridH)", grid)
        self.assertIn("local rows = math.ceil(#group / cols)", grid)
        self.assertIn("Scroll", client)
        self.assertIn("CanvasSize", client)
        self.assertIn('countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)', grid)


if __name__ == "__main__":
    unittest.main(verbosity=2)
