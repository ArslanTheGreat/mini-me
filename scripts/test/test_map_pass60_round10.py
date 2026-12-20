"""Map audit pass 60 round 10: Ten zone changes reuse listener folder source (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round10(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        fn = s[s.index("local function listener_folder("):s.index("local function make_listener_router(")]
        self.assertIn("if keep then child:Destroy() else keep = child end", fn)
        router = s[s.index("local function make_listener_router("):s.index("local function build_one(")]
        self.assertIn('local targetName = "WildlifeCue_" .. species.id', router)
        self.assertIn("if keep == nil then keep = child else child:Destroy() end", router)
        self.assertIn("folders per player: 1", (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
