"""Target 2 ride aside clearance keeps the card off the rider and ride state change snaps clean."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_ride_aside_clearance(self) -> None:
        report_text(self)
        src = comp()
        self.assertIn("local RIDE_CLEARANCE = 4.2", src)
        block = between(src, "local function rideAsideCFrame(rootPart, target, index, riding)", "local function rebuildCards()")
        self.assertIn("if not riding then", block)
        self.assertIn("local need = RIDE_CLEARANCE", block)
        self.assertIn("unit.X, 0, unit.Z", block)
        self.assertIn("if riding ~= lastRiding then", loop_src())
        self.assertIn("table.clear(smoothed)", loop_src())
        out = model_ride_aside((0, 0, 0), (1, 0, 0), 1)
        self.assertGreaterEqual(out[0], 4.2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
