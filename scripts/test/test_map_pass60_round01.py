"""Map audit pass 60 round 01: TravelDoors headless proof saved under captures (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round01(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("PASS60 TRAVELDOORS HEADLESS PROOF OK", s)
        self.assertIn("REAL TravelDoors.luau LOADED", s)
        self.assertIn("REAL Config.Warp LOADED", s)


if __name__ == "__main__":
    unittest.main()
