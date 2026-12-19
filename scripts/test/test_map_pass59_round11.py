"""Map audit pass 59 round 11 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round11(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        router = s[s.index("local function make_listener_router("):s.index("local function build_one(")]
        stop = router[router.index("function router:Stop()"):router.index("function router:Sync(")]
        self.assertIn("for _, sound in pairs(self.active) do", stop)
        self.assertIn("sound:Stop()", stop)
        sync = router[router.index("function router:Sync("):]
        self.assertIn("(position - p).Magnitude > range", sync)
        self.assertIn("sound:Stop()", sync)


if __name__ == "__main__":
    unittest.main()
