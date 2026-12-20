"""Pass 71 source shape keeps old loop pins and BETA/map mirror."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_source_shape(self) -> None:
        report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        loop = loop_src()
        for token in ("local now = smoothed[c.slot]", "now = now:Lerp(target, math.clamp(dt * 9, 0, 1))",
                      "now = finiteCFrame(now, target)", "c.part.CFrame = uprightCFrame(now)",
                      "target = clearCompanionCFrame(r, target)", "target = rideAsideCFrame(r, target, i, riding)",
                      "target = avoidNpcCFrame(r, target, t0 + t)"):
            self.assertIn(token, loop, token)
        for token in ("local function snapCompanionFollow()", "local function isRiding(rootPart)",
                      "local function rideAsideCFrame(rootPart, target, index, riding)",
                      "local function avoidNpcCFrame(rootPart, target, now)", "local function enforceSingleCards()"):
            self.assertIn(token, src, token)
        self.assertNotIn("TweenService", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
