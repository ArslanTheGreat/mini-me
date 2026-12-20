"""Target 2 standing still settles without bob jitter and snaps to the held spot."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_idle_settles_no_jitter(self) -> None:
        report_text(self)
        loop = loop_src()
        self.assertIn("if settled then 0 else math.sin(t * 1.5 + i) * 0.12", loop)
        self.assertIn("if not now or settled then", loop)
        self.assertIn("now = target", loop)
        still = 0.0
        for _ in range(5):
            still, settled = model_still(0.0, 0.25, still)
        self.assertTrue(settled)
        self.assertGreaterEqual(still, 1.2)
        _, settled_now = model_still(1.5, 0.1, still)
        self.assertFalse(settled_now)

if __name__ == "__main__":
    unittest.main(verbosity=2)
