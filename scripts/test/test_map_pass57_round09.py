"""Map audit pass 57 round 09:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round09(unittest.TestCase):
    def test_fix(self):
        for p in TD:
            s = p.read_text(encoding="utf-8")
            build = s[s.index("local function buildDoor"):s.index("-- ---------------------------------------------------------------- arrival")]
            start = s[s.index("function Doors.start()"):s.index("Doors.Config = Cfg")]
            self.assertNotIn("playPassSound", build, str(p))
            self.assertNotIn("playPassSound", start, str(p))
            play = s[s.index("local function playPassSound(rift, riding)"):s.index("local lastTry = {}")]
            self.assertIn('if typeof(rift) ~= "Instance" then return false end', play, str(p))
            self.assertIn('if not (sound and sound:IsA("Sound")) then return false end', play, str(p))
            self.assertIn("prompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId", s, str(p))


if __name__ == "__main__":
    unittest.main()
