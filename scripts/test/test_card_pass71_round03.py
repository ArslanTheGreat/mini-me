"""Target 1 stair clear probes floor and clamps card height so it does not clip or float."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_stair_clear_helper(self) -> None:
        report_text(self)
        src = comp()
        self.assertIn("local STAIR_PROBE_STEP = 1.5", src)
        self.assertIn("local STAIR_FLOAT_MARGIN = 2.4", src)
        self.assertIn("local function stairClearCFrame(rootPart, target)", src)
        block = between(src, "local function stairClearCFrame(rootPart, target)", "local function hideAllCards()")
        for token in ("RaycastParams.new()", "CARD_HALF_H + 4", "Vector3.new(0, -(CARD_HALF_H + 12), 0)", "STAIR_FLOAT_MARGIN", "minY", "maxY"):
            self.assertIn(token, block, token)
        self.assertIn("target = stairClearCFrame(r, target)", loop_src())
        self.assertAlmostEqual(model_stair_clamp(-10.0, 0.0), 2.95)
        self.assertAlmostEqual(model_stair_clamp(20.0, 0.0), 2.95 + 2.4)
        self.assertAlmostEqual(model_stair_clamp(3.5, 0.0), 3.5)

if __name__ == "__main__":
    unittest.main(verbosity=2)
