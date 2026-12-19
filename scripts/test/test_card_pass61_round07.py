"""Pass 61 round 07: the family grid pins its computed column count so the reserved bar height is exact."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_family_grid_max_cells(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = layout_src(src)
        self.assertIn("filterLayout.FillDirectionMaxCells = cols", block)
        self.assertLess(block.index("local fm = CardArt.filterLayoutMetrics(#filterOrder, screenW)"), block.index("filterLayout.FillDirectionMaxCells = cols"))
        self.assertLess(block.index("filterLayout.FillDirectionMaxCells = cols"), block.index("filterLayout.CellSize = UDim2.fromOffset(cellW, FILTER_H)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
