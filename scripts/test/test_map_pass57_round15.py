"""Map audit pass 57 round 15:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round15(unittest.TestCase):
    def test_fix(self):
        for p in DC:
            s = p.read_text(encoding="utf-8")
            self.assertIn('DayCycle.PHASE_ATTRIBUTE = "HG_DayPhase"', s, str(p))
            self.assertIn("function DayCycle.phaseFor(hour)", s, str(p))
            phase = s[s.index("function DayCycle.phaseFor(hour)"):s.index("function DayCycle.preset(hour)")]
            self.assertIn('if h >= 5 and h < 8 then return "dawn" end', phase, str(p))
            self.assertIn('if h >= 8 and h < 18 then return "day" end', phase, str(p))
            self.assertIn('if h >= 18 and h < 21 then return "dusk" end', phase, str(p))
            self.assertIn('return "night"', phase, str(p))


if __name__ == "__main__":
    unittest.main()
