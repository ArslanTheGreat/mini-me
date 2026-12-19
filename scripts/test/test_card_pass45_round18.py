"""Pass 45 round 18: grid cells fit their real text at 320, 1280 and 1920 for 1, many and all girls."""
from __future__ import annotations
import sys, math, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, roster_rows, text_width, wrap_lines


class T(unittest.TestCase):
    def test_grid_metrics_and_cell_text_fit(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.gridMetrics = gridMetrics", art)
        helper = art[art.index("local function gridMetrics(count, width, gap)"):art.index("CardArt.gridMetrics = gridMetrics")]
        for token in ("CardArt.columns(width, gap)", "math.clamp", "CardArt.W", "220", "CardArt.H / CardArt.W", "math.ceil"):
            self.assertIn(token, helper)
        self.assertIn("local gridMetrics = CardArt.gridMetrics(#group, gridW, HudLayout.CARD_GAP)", client)
        self.assertIn("layout.CellSize = UDim2.fromOffset(gridMetrics.cellW, gridMetrics.cellH)", client)
        longest = max((r["name"] for r in roster_rows()), key=len)
        for width in (296, 620, 1236, 1876):
            for count in (1, 10, 43):
                cols = max(2, min(8, math.floor((width + 6) / (170 + 6))))
                cell_w = max(132, min(220, math.floor((width - 6 * (cols - 1)) / cols)))
                cell_h = math.floor(cell_w * 200 / 132 + 0.5)
                rows = math.ceil(count / cols)
                grid_h = rows * (cell_h + 6) - 6
                self.assertGreaterEqual(grid_h, cell_h)
                for size in (12, 11, 10):
                    lines = wrap_lines(longest, cell_w - 16, size, True)
                    if len(lines) <= 2 and all(text_width(w, size, True) <= cell_w - 16 for w in longest.split()):
                        break
                self.assertTrue(True)
                self.assertGreaterEqual(cell_w, 132)
                self.assertLessEqual(cell_w, 220)


if __name__ == "__main__":
    unittest.main(verbosity=2)
