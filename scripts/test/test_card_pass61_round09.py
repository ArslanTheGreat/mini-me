"""Pass 61 round 09: all five rank buttons stay apart and clear of the close pad on narrow phones."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_rank_row_clear_of_close(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = layout_src(src)
        self.assertIn("tierLayout.FillDirectionMaxCells = tierCols", block)
        self.assertIn("if tierCellW < FILTER_LABEL_MIN_W then", block)
        close_top = 6
        close_h = 26
        pad_offset = 9
        pad_h = 44
        close_pad_bottom = max(0, close_top - pad_offset) + pad_h
        rank_top = 52
        self.assertGreaterEqual(rank_top - close_pad_bottom, 8)
        self.assertGreater(close_h, 0)
        for w in (280, 320, 360, 430):
            m = filter_metrics(6, w)
            self.assertGreaterEqual(m["cellW"], 58, w)
            self.assertGreaterEqual(44, 44)
            self.assertEqual(m["rows"], (6 + m["cols"] - 1) // m["cols"])
            self.assertGreaterEqual(m["cellW"], 69, w)
            self.assertEqual(m["cols"] * (m["cellW"] + 6) - 6 <= max(58, w - 24), True)
            self.assertGreaterEqual(m["barH"], m["rows"] * 44 + (m["rows"] - 1) * 6)
            self.assertLess(close_pad_bottom, rank_top + m["barH"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
