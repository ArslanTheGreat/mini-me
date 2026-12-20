"""Target 1 party spacing helper and constants keep three cards from stacking."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_party_spacing_helper(self) -> None:
        doc = report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local PARTY_SPACING = 4.2", src)
        self.assertIn("local PARTY_SPACING_PASSES = 2", src)
        self.assertIn("local function partySpacingCFrame(rootPart, target, index, placed)", src)
        block = between(src, "local function partySpacingCFrame(rootPart, target, index, placed)", "local function hideAllCards()")
        for token in ("PARTY_SPACING", "flatBack", "for _ = 1, PARTY_SPACING_PASSES do", "table.insert", "CFrame.new(cand.Position +"):
            self.assertIn(token, block, token)
        out = model_party_spacing([(2, -1.7, 5.8), (2, -1.7, 5.8), (2, -1.7, 5.8)])
        for i in range(1, 3):
            d = math.sqrt((out[i][0] - out[i - 1][0]) ** 2 + (out[i][2] - out[i - 1][2]) ** 2)
            self.assertGreaterEqual(d, 4.2 - 1e-6)
        self.assertIn("Target 1", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
