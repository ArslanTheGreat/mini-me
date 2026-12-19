"""Map audit pass 57 round 16:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round16(unittest.TestCase):
    def test_fix(self):
        for p in DC:
            s = p.read_text(encoding="utf-8")
            self.assertIn("local PHASE_SOUND = {", s, str(p))
            self.assertIn('id = "rbxasset://sounds/electronicpingshort.wav"', s, str(p))
            self.assertIn("volume = 0.35", s, str(p))
            self.assertIn("speeds = { dawn = 0.9, day = 1.0, dusk = 0.8, night = 0.65 }", s, str(p))
            ensure = s[s.index("local function ensurePhaseSound()"):s.index("local function playPhaseSound(phase)")]
            self.assertIn('workspace:FindFirstChild("DayPhaseSound")', ensure, str(p))
            self.assertIn('made.Name = "DayPhaseSound"', ensure, str(p))
            self.assertIn("made.Looped = false", ensure, str(p))
            self.assertIn("made.PlayOnRemove = false", ensure, str(p))
            self.assertIn("made.Parent = workspace", ensure, str(p))
            self.assertIn("pcall(function()", ensure, str(p))


if __name__ == "__main__":
    unittest.main()
