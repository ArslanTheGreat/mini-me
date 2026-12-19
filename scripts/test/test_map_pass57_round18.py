"""Map audit pass 57 round 18:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round18(unittest.TestCase):
    def test_fix(self):
        for p in DC:
            s = p.read_text(encoding="utf-8")
            announce = s[s.index("local function announcePhase"):s.index("local function colourClose")]
            self.assertIn("if lastPhase == nil then", announce, str(p))
            self.assertIn("lastPhase = phase", announce, str(p))
            self.assertIn("return false", announce, str(p))
            self.assertIn("if phase == lastPhase then\n\t\treturn false\n\tend", announce, str(p))
            self.assertIn("if allowPlay then\n\t\tplayPhaseSound(phase)\n\tend", announce, str(p))
            self.assertIn('workspace:SetAttribute(DayCycle.PHASE_ATTRIBUTE, phase)', announce, str(p))
            stop = s[s.index("function DayCycle.stop()"):]
            self.assertIn("lastPhase = nil", stop, str(p))


if __name__ == "__main__":
    unittest.main()
