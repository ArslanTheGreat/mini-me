"""Map audit pass 62 round 11: Zone bed travel proof saved (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round11(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "zone-bed-travel-proof.log").read_text(encoding="utf-8")
        self.assertIn("PASS62 ZONE BED TRAVEL PROOF OK", s)
        self.assertIn("OLD BED STOPPED BEFORE TRAVEL: 1", s)


if __name__ == "__main__":
    unittest.main()
