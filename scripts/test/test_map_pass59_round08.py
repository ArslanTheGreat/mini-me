"""Map audit pass 59 round 08 (TEST ONLY)."""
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


class MapPass59Round08(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        fn = s[s.index("local function listener_folder("):s.index("local function make_listener_router(")]
        self.assertIn("if keep then child:Destroy() else keep = child end", fn)
        router = s[s.index("local function make_listener_router("):s.index("local function build_one(")]
        self.assertIn('local targetName = "WildlifeCue_" .. species.id', router)
        self.assertIn("child:Destroy()", router)


if __name__ == "__main__":
    unittest.main()
