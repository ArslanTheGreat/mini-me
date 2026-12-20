"""Target 1 narrow lane spacing steps back along the lane and re-clears walls."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_narrow_lane_spacing(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        block = between(src, "local function partySpacingCFrame(rootPart, target, index, placed)", "local function hideAllCards()")
        self.assertIn("local back = -rootCf.LookVector", block)
        self.assertIn("flatBack", block)
        self.assertIn("ux, uz = flatBack.X, flatBack.Z", block)
        self.assertIn("target = clearCompanionCFrame(r, target)", loop)
        self.assertIn("target = partySpacingCFrame(r, target, i, placed)", loop)
        self.assertIn("local placed = {}", loop)
        self.assertIn("table.insert(placed, target)", loop)
        out = model_party_spacing([(1.8, -1.7, 5.8), (1.8, -1.7, 5.8), (1.8, -1.7, 5.8)])
        self.assertGreaterEqual(out[1][2] - out[0][2], 4.2 - 1e-4)
        self.assertGreaterEqual(out[2][2] - out[1][2], 4.2 - 1e-4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
