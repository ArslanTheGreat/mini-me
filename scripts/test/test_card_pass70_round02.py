"""Target 1 a large root jump snaps once and an ordinary walk does not."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_zone_jump_threshold(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        self.assertIn("if lastRootPos and (rootPos - lastRootPos).Magnitude > ZONE_SNAP_DISTANCE then", loop)
        self.assertIn("snapCompanionFollow()", loop)
        self.assertIn("lastRootPos = rootPos", loop)
        self.assertTrue(model_zone_snap((0, 0, 0), (0, 0, 60)))
        self.assertFalse(model_zone_snap((0, 0, 0), (0, 0, 3)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
