"""Map audit pass 57 round 19:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round19(unittest.TestCase):
    def test_fix(self):
        for p in DC:
            s = p.read_text(encoding="utf-8")
            apply = s[s.index("function DayCycle.apply(hour, force)"):s.index("function DayCycle.hour()")]
            self.assertIn("announcePhase(p.hour, true)", apply, str(p))
            self.assertLess(apply.index("workspace:SetAttribute(DayCycle.HOUR_ATTRIBUTE"), apply.index("announcePhase(p.hour, true)"), str(p))
            self.assertLess(apply.index("announcePhase(p.hour, true)"), apply.rindex("return true"), str(p))
            announce = s[s.index("local function announcePhase"):s.index("local function colourClose")]
            self.assertEqual(announce.count("playPhaseSound(phase)"), 1, str(p))
            self.assertLess(announce.index("if phase == lastPhase then"), announce.index("playPhaseSound(phase)"), str(p))


if __name__ == "__main__":
    unittest.main()
