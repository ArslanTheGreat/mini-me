"""Target 1 full party of three on the Great Tree route keeps spacing and never takes a lower-level shortcut."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_great_tree_party_three(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        self.assertIn("local placed = {}", loop)
        self.assertIn("target = routeGuardCFrame(r, target, smoothed[c.slot])", loop)
        self.assertIn("target = partySpacingCFrame(r, target, i, placed)", loop)
        placed = model_party_route(0.0, [(8.0, -1.7, 5.8), (8.2, -1.7, 6.0), (7.9, -1.7, 5.7)], [-12.0])
        for p in placed:
            self.assertLessEqual(abs(p[0]), 8.0 + 1e-6)
        spaced = model_party_route(0.0, [(2.0, -1.7, 5.8)] * 3, [0.0])
        for i in range(1, 3):
            d = math.sqrt((spaced[i][0] - spaced[i - 1][0]) ** 2 + (spaced[i][2] - spaced[i - 1][2]) ** 2)
            self.assertGreaterEqual(d, 4.2 - 1e-4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
