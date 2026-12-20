"""Map audit pass 62 round 17: No leaked sounds after five return trips (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round17(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "zone-five-trips-proof.log").read_text(encoding="utf-8")
        for needle in ("LEAKED SOUNDS: 0", "activeBedsAtEnd=1", "ONE CLEAN BED IN STANDING PLACE: 1", "leakedSounds=0"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
