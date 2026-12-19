"""Map audit pass 59 round 13 (TEST ONLY)."""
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


class MapPass59Round13(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("local function cue_range(species)", s)
        self.assertIn("range = cue_range(species)", s)
        build = s[s.index("local function build_one("):s.index("local function nearest_player(")]
        self.assertIn("make_listener_router(species, cue, pitch, cue_range(species))", build)
        self.assertIn("sound = sound,", build)
        self.assertIn("sound = nil", build)


if __name__ == "__main__":
    unittest.main()
