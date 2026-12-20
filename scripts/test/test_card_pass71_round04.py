"""Target 1 full party of three on a stair keeps spacing and stays in floor bounds."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_party_three_stair(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        self.assertIn("for i, c in ipairs(cards) do", loop)
        self.assertIn("target = partySpacingCFrame(r, target, i, placed)", loop)
        self.assertIn("target = stairClearCFrame(r, target)", loop)
        lane = model_party_spacing([(2.0, -1.7, 5.8), (2.1, -1.7, 6.0), (1.9, -1.7, 5.7)])
        ys = [model_stair_clamp(p[1] + 3.0, 0.0) for p in lane]
        for y in ys:
            self.assertGreaterEqual(y, 2.95)
            self.assertLessEqual(y, 2.95 + 2.4)
        for i in range(1, 3):
            d = math.sqrt((lane[i][0] - lane[i - 1][0]) ** 2 + (lane[i][2] - lane[i - 1][2]) ** 2)
            self.assertGreaterEqual(d, 4.19)

if __name__ == "__main__":
    unittest.main(verbosity=2)
