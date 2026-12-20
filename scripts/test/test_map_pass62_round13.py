"""Map audit pass 62 round 13: New place starts its own bed once (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round13(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "zone-bed-travel-proof.log").read_text(encoding="utf-8")
        for needle in ("NEW PLACE BED ONCE: 1", "newBedPlays=1", "folders=1"):
            self.assertIn(needle, s)
        z = ZS.read_text(encoding="utf-8")
        self.assertIn("if travelMuted then", z)


if __name__ == "__main__":
    unittest.main()
