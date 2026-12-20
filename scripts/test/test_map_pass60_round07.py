"""Map audit pass 60 round 07: TravelDoors disabled prompt no play count (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round07(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "traveldoors-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("DISABLED DOOR PASS PLAYS: 0", s)
        self.assertIn("DISABLED PROMPT ENABLED: false", s)


if __name__ == "__main__":
    unittest.main()
