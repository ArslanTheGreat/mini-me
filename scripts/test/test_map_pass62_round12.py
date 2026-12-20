"""Map audit pass 62 round 12: Old zone bed stops on travel start (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round12(unittest.TestCase):
    def test_fix(self):
        s = (CAP / "zone-bed-travel-proof.log").read_text(encoding="utf-8")
        self.assertIn("activeBedsAtTravel=0", s)
        self.assertIn("oldBedStops=3", s)
        z = ZS.read_text(encoding="utf-8")
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelState"), on_travel_state', z)
        self.assertIn("stop_all_beds()", z)
        self.assertIn("local traveling = state == \"trying\" or state == \"asked\"", z)


if __name__ == "__main__":
    unittest.main()
