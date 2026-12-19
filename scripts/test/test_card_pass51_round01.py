"""Pass 51 round 01: fresh 0 met collection reads 0 / 43 met and marks completion state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, grid_src, text_width


class T(unittest.TestCase):
    def test_fresh_zero_met_count(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(client)
        self.assertIn("local metCount, total = 0, 0", grid)
        self.assertIn("CardArt.binderSummary(visibleMet, visibleTotal)", grid)
        self.assertIn('countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)', grid)
        self.assertIn('countLabel.Size = UDim2.new(0, 100, 0, 16)', client)
        self.assertLessEqual(text_width("0 / 43 met", 12, True), 100 - 4)
        self.assertIn("local function binderSummary(met, total): string", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
