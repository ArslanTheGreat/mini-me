"""Pass 61 round 08: each rank cell keeps the 69 px label minimum and 44 px thumb height."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_rank_touch_minimum(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = layout_src(src)
        self.assertIn("local FILTER_LABEL_MIN_W = 69", src)
        self.assertIn("if tierCellW < FILTER_LABEL_MIN_W then\n\t\ttierCellW = FILTER_LABEL_MIN_W\n\tend", block)
        self.assertLess(block.index("if tierCellW < FILTER_LABEL_MIN_W then"), block.index("local tierRows = math.ceil(tierCount / tierCols)"))
        self.assertIn("local FILTER_H = 44", src)
        self.assertIn("local FILTER_MIN_W = 58", src)
        self.assertIn("local FILTER_GAP = 6", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
