"""Map audit pass 57 round 17:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round17(unittest.TestCase):
    def test_fix(self):
        for p in DC:
            s = p.read_text(encoding="utf-8")
            play = s[s.index("local function playPhaseSound(phase)"):s.index("local function colourClose")]
            self.assertIn("sound.SoundId = PHASE_SOUND.id", play, str(p))
            self.assertIn("sound.PlaybackSpeed = speed", play, str(p))
            self.assertIn("sound.Volume = PHASE_SOUND.volume", play, str(p))
            self.assertIn("sound.Looped = false", play, str(p))
            self.assertIn("sound.PlayOnRemove = false", play, str(p))
            self.assertIn("if sound.IsPlaying then", play, str(p))
            self.assertIn("sound:Stop()", play, str(p))
            self.assertIn("sound.TimePosition = 0", play, str(p))
            self.assertEqual(play.count(":Play()"), 1, str(p))
            self.assertIn("phasePlays += 1", play, str(p))
            self.assertIn("workspace:SetAttribute(DayCycle.PHASE_PLAYS_ATTRIBUTE, phasePlays)", play, str(p))
            self.assertIn("announcePhase(p.hour, true)", s, str(p))


if __name__ == "__main__":
    unittest.main()
