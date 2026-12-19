"""Map audit pass 59 round 12 (TEST ONLY)."""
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


class MapPass59Round12(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        router = s[s.index("local function make_listener_router("):s.index("local function build_one(")]
        self.assertIn("setmetatable(router, { __index = function(t, key)", router)
        self.assertIn('if key == "IsPlaying" then', router)
        self.assertIn("if sound and sound.IsPlaying then return true end", router)
        self.assertIn("return false", router)


if __name__ == "__main__":
    unittest.main()
