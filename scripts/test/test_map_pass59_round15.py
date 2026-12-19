"""Map audit pass 59 round 15 (TEST ONLY)."""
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


class MapPass59Round15(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("local inZone = distance <= state.range", s)
        self.assertIn("if state.sound then\n\t\t\tif not inZone then", s)
        self.assertIn("state.sound:Stop()", s)
        self.assertIn("if not state.sound.IsPlaying then", s)
        self.assertIn("state.sound:Play()", s)
        self.assertIn("IN RANGE PLAYS: 1", (CAP58 / "wildlife-headless-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
