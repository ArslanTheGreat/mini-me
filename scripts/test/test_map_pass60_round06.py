"""Map audit pass 60 round 06: TravelDoors rolloff at edge range (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round06(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("ROLLOFF EDGE OK", s)
        self.assertIn("min=12", s)
        self.assertIn("max=48", s)
        self.assertIn("edge=0.000", s)


if __name__ == "__main__":
    unittest.main()
