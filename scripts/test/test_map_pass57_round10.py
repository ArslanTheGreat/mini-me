"""Map audit pass 57 round 10:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round10(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local ZONE_BEDS = {", s)
        self.assertIn('cinder = { "wind", "drip", "rumble" }', s)
        self.assertIn('abyss = { "ocean", "sonar" }', s)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn("stop_zone(activeZone)", refresh)
        self.assertLess(refresh.index("stop_zone(activeZone)"), refresh.index("start_zone(zone)"))


if __name__ == "__main__":
    unittest.main()
