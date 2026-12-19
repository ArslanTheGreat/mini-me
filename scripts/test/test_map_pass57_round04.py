"""Map audit pass 57 round 04:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round04(unittest.TestCase):
    def test_fix(self):
        for p in TD:
            s = p.read_text(encoding="utf-8")
            self.assertIn("local PASS_SOUND = {", s, str(p))
            self.assertIn('walkId = "rbxasset://sounds/electronicpingshort.wav"', s, str(p))
            self.assertIn('rideId = "rbxasset://sounds/swordslash.wav"', s, str(p))
            self.assertIn("walkSpeed = 0.85", s, str(p))
            self.assertIn("rideSpeed = 1.15", s, str(p))
            self.assertIn("rollOff = 48", s, str(p))
            self.assertIn("volume = 0.4", s, str(p))


if __name__ == "__main__":
    unittest.main()
