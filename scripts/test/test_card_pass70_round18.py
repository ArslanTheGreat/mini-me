"""Pass 70 companion helpers keep exact source shape and BETA/map mirror."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_source_shape(self) -> None:
        report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        for token in ("local RIDE_FOLLOW_RATE = 18", "local RIDE_CLEARANCE = 4.2", "local ZONE_SNAP_DISTANCE = 48",
                      "local NPC_CLEARANCE = 4.5", "local NPC_NEAR = 14", "local function snapCompanionFollow()",
                      "local function isRiding(rootPart)", "local function rideAsideCFrame(rootPart, target, index, riding)",
                      "local function collectNpcPrompts(now)", "local function avoidNpcCFrame(rootPart, target, now)"):
            self.assertIn(token, src, token)
        self.assertNotIn("TweenService", src)
        self.assertNotIn("while true do", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
