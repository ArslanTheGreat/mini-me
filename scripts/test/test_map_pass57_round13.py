"""Map audit pass 57 round 13:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round13(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local function stop_sound(name)", s)
        stop = s[s.index("local function stop_sound(name)"):s.index("local function start_zone(zone)")]
        self.assertIn("sound.Volume = 0", stop)
        self.assertIn("sound:Stop()", stop)
        self.assertNotIn("task.delay(0.65", s)
        stopall = s[s.index("function ZoneSoundscape.stop()"):]
        self.assertIn("stop_zone(activeZone)", stopall)
        self.assertIn("activeZone = nil", stopall)


if __name__ == "__main__":
    unittest.main()
