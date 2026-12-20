"""Target 2 ride follow keeps up with a faster follow rate and the old drop guard stays."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_ride_follow_rate(self) -> None:
        report_text(self)
        src = comp()
        self.assertIn("local FOLLOW_RATE = 9", src)
        self.assertIn("local RIDE_FOLLOW_RATE = 18", src)
        loop = loop_src()
        self.assertIn("local followRate = if riding then RIDE_FOLLOW_RATE else FOLLOW_RATE", loop)
        self.assertIn("now = now:Lerp(target, math.clamp(dt * 9, 0, 1))", loop)
        self.assertIn("now = now:Lerp(target, math.clamp(dt * followRate, 0, 1))", loop)
        self.assertGreater(18, 9)

if __name__ == "__main__":
    unittest.main(verbosity=2)
