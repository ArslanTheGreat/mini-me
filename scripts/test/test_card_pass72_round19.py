"""Pass 72 source shape keeps old loop pins and new route/respawn/travel overlay helpers."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_source_shape(self) -> None:
        report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        loop = loop_src()
        for token in ("local now = smoothed[c.slot]", "now = now:Lerp(target, math.clamp(dt * 9, 0, 1))",
                      "now = finiteCFrame(now, target)", "c.part.CFrame = uprightCFrame(now)",
                      "target = clearCompanionCFrame(r, target)", "target = partySpacingCFrame(r, target, i, placed)",
                      "target = stairClearCFrame(r, target)", "target = rideAsideCFrame(r, target, i, riding)",
                      "target = avoidNpcCFrame(r, target, t0 + t)", "target = routeGuardCFrame(r, target, smoothed[c.slot])"):
            self.assertIn(token, loop, token)
        for token in ("local function routeGuardCFrame(rootPart, target, fallback)", "local function snapCompanionFollow()",
                      "local function enforceSingleCards()", "local function overlayOpen(): boolean",
                      "local function isRiding(rootPart)", "local function avoidNpcCFrame(rootPart, target, now)"):
            self.assertIn(token, src, token)
        self.assertNotIn("TweenService", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
