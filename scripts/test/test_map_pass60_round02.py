"""Map audit pass 60 round 02: TravelDoors walk cue proof (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round02(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("WALK CUE OK", s)
        self.assertIn("rbxasset://sounds/electronicpingshort.wav", s)
        self.assertIn("plays=1", s)


if __name__ == "__main__":
    unittest.main()
