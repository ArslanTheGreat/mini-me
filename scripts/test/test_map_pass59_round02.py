"""Map audit pass 59 round 02 (TEST ONLY)."""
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


class MapPass59Round02(unittest.TestCase):
    def test_fix(self):
        s = (CAP58 / "wildlife-headless-proof.log").read_text(encoding="utf-8")
        self.assertIn("IN RANGE PLAYS: 1", s)
        self.assertIn("OUT OF RANGE NEVER PLAYS: 0", s)
        self.assertIn("NO ARRIVAL BURST: 1", s)


if __name__ == "__main__":
    unittest.main()
