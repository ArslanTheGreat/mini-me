"""Card audit pass 41 round 17: collection grid subtracts scroll padding at 320 and wide screens."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read, grid_layout


class T(unittest.TestCase):
    def test_grid_padding_and_expected_sizes(self) -> None:
        src = read(CARDS)
        self.assertIn("if scroll.AbsoluteSize.X > 6 then", src)
        self.assertIn("gridW = math.max(1, math.min(gridW, scroll.AbsoluteSize.X - 6))", src)
        expected = {320: (2, 142), 1024: (5, 194), 1280: (7, 173), 1920: (8, 220)}
        for view_w, (cols, card_w) in expected.items():
            got_cols, got_w, got_h = grid_layout(view_w)
            self.assertEqual((got_cols, got_w), (cols, card_w), "view width %d" % view_w)
            grid_w = view_w - 30.0
            row_w = cols * got_w + 6 * (cols - 1)
            self.assertLessEqual(row_w, grid_w, "row overruns content width at %d" % view_w)
            self.assertGreater(got_h, 200)


if __name__ == "__main__":
    unittest.main(verbosity=2)
