"""Target 1 route guard constants keep cards on the route floor and off lower levels."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_route_guard_helper(self) -> None:
        doc = report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local ROUTE_DROP_LIMIT = 4.5", src)
        self.assertIn("local ROUTE_PULLBACK_STEPS = 6", src)
        self.assertIn("local ROUTE_PULLBACK_STEP = 13 / 20", src)
        self.assertIn("local ROUTE_SIDE_STEP = 2.4", src)
        self.assertIn("local function routeGuardCFrame(rootPart, target, fallback)", src)
        block = between(src, "local function routeGuardCFrame(rootPart, target, fallback)", "local function hideAllCards()")
        for token in ("ROUTE_DROP_LIMIT", "ROUTE_PULLBACK_STEPS", "ROUTE_PULLBACK_STEP", "ROUTE_SIDE_STEP", "routeFloorAt", "fallback", "finiteCFrame"):
            self.assertIn(token, block, token)
        out = model_route_guard(0.0, [-12.0])
        self.assertGreater(out[0], 0.0)
        self.assertLessEqual(abs(out[2]), 4.0)
        self.assertIn("Target 1", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
