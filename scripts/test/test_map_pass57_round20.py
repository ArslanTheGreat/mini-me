"""Map audit pass 57 round 20:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round20(unittest.TestCase):
    def test_fix(self):
        self.assertEqual(DC[0].read_text(encoding="utf-8"), DC[1].read_text(encoding="utf-8"), "DayCycle BETA/map copies differ")
        for p in DC:
            s = p.read_text(encoding="utf-8")
            phase = s[s.index("function DayCycle.phaseFor(hour)"):s.index("function DayCycle.preset(hour)")]
            self.assertIn('if type(hour) ~= "number" and type(hour) ~= "string" then', phase, str(p))
            self.assertIn("if h ~= h or h == math.huge or h == -math.huge then", phase, str(p))
            self.assertIn("h = h % 24", phase, str(p))
            ensure = s[s.index("local function ensurePhaseSound()"):s.index("local function playPhaseSound(phase)")]
            self.assertIn("pcall(function()", ensure, str(p))


if __name__ == "__main__":
    unittest.main()
