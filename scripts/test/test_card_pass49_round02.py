"""Pass 49 round 02: every face and detail label renders readable on a 320-430 px phone."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, grid_cell, page_metrics


class T(unittest.TestCase):
    def test_rendered_phone_sizes(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 13)
        for view in (320, 360, 375, 390, 414, 430):
            cell = grid_cell(view)
            scale = max(1.0, cell / 132.0)
            self.assertGreaterEqual(round(size * scale, 2), 14.0, (view, cell))
            if view == 320:
                self.assertGreaterEqual(round(13 * scale, 2), 13.9)
            page_w, page_h = page_metrics(view)
            self.assertGreaterEqual(page_w, 268)
            self.assertGreaterEqual(page_h, 280)
            self.assertGreaterEqual(size, 14, view)


if __name__ == "__main__":
    unittest.main(verbosity=2)
