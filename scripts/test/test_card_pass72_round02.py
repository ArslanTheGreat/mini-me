"""Target 1 route guard side steps blocking geometry and loop guards each slot with fallback."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_route_guard_loop(self) -> None:
        report_text(self)
        src = comp()
        loop = loop_src()
        block = between(src, "local function routeGuardCFrame(rootPart, target, fallback)", "local function hideAllCards()")
        self.assertIn("workspace:Raycast(origin, delta, params)", block)
        self.assertIn("flatRight * (step * sign)", block)
        self.assertIn("routeFloorAt(trial.Position, params)", block)
        self.assertIn("rootFloor - ROUTE_DROP_LIMIT", block)
        self.assertIn("target = routeGuardCFrame(r, target, smoothed[c.slot])", loop)
        self.assertIn("target = stairClearCFrame(r, target)", loop)
        self.assertIn("c.part.CFrame = uprightCFrame(now)", loop)

if __name__ == "__main__":
    unittest.main(verbosity=2)
