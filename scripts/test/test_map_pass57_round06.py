"""Map audit pass 57 round 06:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round06(unittest.TestCase):
    def test_fix(self):
        for p in TD:
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function isRiding(player)", s, str(p))
            self.assertIn('player:GetAttribute("HG_Ride")', s, str(p))
            self.assertIn('char:GetAttribute("HG_Ride")', s, str(p))
            self.assertIn("local function playPassSound(rift, riding)", s, str(p))
            self.assertIn("sound.SoundId = if riding then PASS_SOUND.rideId else PASS_SOUND.walkId", s, str(p))
            self.assertIn("sound.PlaybackSpeed = if riding then PASS_SOUND.rideSpeed else PASS_SOUND.walkSpeed", s, str(p))
            self.assertIn("if sound.IsPlaying then", s, str(p))
            self.assertIn("sound:Stop()", s, str(p))
            self.assertIn("sound.TimePosition = 0", s, str(p))
            self.assertIn("sound:Play()", s, str(p))
            self.assertIn('rift:SetAttribute("PassSoundPlays"', s, str(p))


if __name__ == "__main__":
    unittest.main()
