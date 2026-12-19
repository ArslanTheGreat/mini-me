"""Map audit pass 57 round 05:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round05(unittest.TestCase):
    def test_fix(self):
        for p in TD:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local passSound = rift:FindFirstChild("PassSound")', s, str(p))
            self.assertIn('if not (passSound and passSound:IsA("Sound")) then', s, str(p))
            self.assertIn('passSound.Name = "PassSound"', s, str(p))
            self.assertIn("passSound.Parent = rift", s, str(p))
            self.assertIn("passSound.Looped = false", s, str(p))
            self.assertIn("passSound.PlayOnRemove = false", s, str(p))
            self.assertIn("passSound.RollOffMaxDistance = PASS_SOUND.rollOff", s, str(p))
            self.assertIn("passSound.PlaybackSpeed = PASS_SOUND.walkSpeed", s, str(p))


if __name__ == "__main__":
    unittest.main()
