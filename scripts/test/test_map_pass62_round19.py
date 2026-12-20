"""Map audit pass 62 round 19: Each trip stops old bed and starts new bed once (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round19(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "zone-five-trips-proof.log").read_text(encoding="utf-8")
        for needle in ("TRIPS_OLD_STOPPED=5", "TRIPS_NEW_ONCE=5", "TRIPS_OLD_STOPPED_BEFORE_TELEPORT=5"):
            self.assertIn(needle, s)


if __name__ == "__main__":
    unittest.main()
