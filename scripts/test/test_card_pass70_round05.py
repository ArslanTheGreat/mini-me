"""Target 2 ride detection reads HG_Ride and HG_Riding on player and character."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_ride_detection(self) -> None:
        doc = report_text(self)
        src = comp()
        self.assertIn("local function isRiding(rootPart)", src)
        block = between(src, "local function isRiding(rootPart)", "local function collectNpcPrompts")
        for token in ('GetAttribute("HG_Ride")', 'GetAttribute("HG_Riding")', "player.Character", "nonEmpty", "return true"):
            self.assertIn(token, block, token)
        self.assertIn("local riding = isRiding(r)", loop_src())
        self.assertIn("Target 2", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
