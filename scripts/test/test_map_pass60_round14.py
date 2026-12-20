"""Map audit pass 60 round 14: Missing SoundAsset cue skip in build_one (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round14(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        build = s[s.index("local function build_one("):s.index("local function nearest_player(")]
        self.assertIn('type(cue.id) == "string" and cue.id ~= ""', build)
        self.assertIn("if not warnedCues[species.cue] then", build)
        self.assertIn("warnings=1", (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
