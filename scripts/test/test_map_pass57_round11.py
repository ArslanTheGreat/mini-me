"""Map audit pass 57 round 11:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round11(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local function start_zone(zone)", s)
        start = s[s.index("local function start_zone(zone)"):s.index("local function refresh()")]
        self.assertIn("if sound and not sound.IsPlaying then", start)
        self.assertIn("sound:Play()", start)
        self.assertIn("plays[name] = (plays[name] or 0) + 1", start)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertEqual(refresh.count("start_zone(zone)"), 1)
        self.assertLess(refresh.index("if zone ~= activeZone then"), refresh.index("start_zone(zone)"))


if __name__ == "__main__":
    unittest.main()
