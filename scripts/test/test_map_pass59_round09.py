"""Map audit pass 59 round 09 (TEST ONLY)."""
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


class MapPass59Round09(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        router = s[s.index("local function make_listener_router("):s.index("local function build_one(")]
        play = router[router.index("function router:Play()"):router.index("function router:Stop()")]
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", play)
        self.assertIn("local distance = (position - p).Magnitude", play)
        self.assertIn("if distance <= self.range then", play)
        self.assertIn("sound:Play()", play)


if __name__ == "__main__":
    unittest.main()
