"""Target 2 walking after a stand starts from the settled spot with no snap back to an old spot."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_stop_start_no_snap_back(self) -> None:
        report_text(self)
        loop = loop_src()
        self.assertIn("now = now:Lerp(target, math.clamp(dt * 9, 0, 1))", loop)
        self.assertIn("now = now:Lerp(target, math.clamp(dt * followRate, 0, 1))", loop)
        self.assertIn("if riding ~= lastRiding then", loop)
        self.assertIn("lastMovePos = rootPos", loop)
        still, settled = model_still(0.0, 0.25, 0.0)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        self.assertTrue(settled)
        settled_pos = 5.8
        target = 7.5
        moved = model_lerp(settled_pos, target, 9.0, 0.1)
        self.assertGreater(moved, settled_pos)
        self.assertLess(moved, target)
        still, settled = model_still(1.0, 0.1, still)
        self.assertFalse(settled)
        self.assertEqual(still, 0.0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
