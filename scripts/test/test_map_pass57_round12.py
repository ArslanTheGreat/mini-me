"""Map audit pass 57 round 12:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round12(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        ensure = s[s.index("local function ensure_bed"):s.index("local function set_mix")]
        self.assertIn("if existing then\n\t\treturn existing\n\tend", ensure)
        self.assertEqual(ensure.count('Instance.new("Sound")'), 1)
        start = s[s.index("local function start_zone(zone)"):s.index("local function refresh()")]
        self.assertIn("if sound and not sound.IsPlaying then", start)
        self.assertLess(start.index("if sound and not sound.IsPlaying then"), start.index("sound:Play()"))


if __name__ == "__main__":
    unittest.main()
