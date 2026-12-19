"""Pass 61 round 06: the tier grid pins its computed column count so narrow widths cannot add a row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_tier_grid_max_cells(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = layout_src(src)
        self.assertIn("local tierCols = math.max(1, math.min(#tierOrder, math.floor((width + FILTER_GAP) / (FILTER_MIN_W + FILTER_GAP))))", block)
        self.assertIn("tierLayout.FillDirectionMaxCells = tierCols", block)
        self.assertLess(block.index("local tierCols = math.max(1, math.min(#tierOrder"), block.index("tierLayout.FillDirectionMaxCells = tierCols"))
        self.assertLess(block.index("tierLayout.FillDirectionMaxCells = tierCols"), block.index("tierLayout.CellSize = UDim2.fromOffset(tierCellW, FILTER_H)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
