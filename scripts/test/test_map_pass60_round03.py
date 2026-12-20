"""Map audit pass 60 round 03: TravelDoors ride cue proof (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round03(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("RIDE CUE OK", s)
        self.assertIn("rbxasset://sounds/swordslash.wav", s)
        self.assertIn("speed=1.15", s)


if __name__ == "__main__":
    unittest.main()
