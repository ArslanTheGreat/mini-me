"""Map audit pass 57 round 14:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round14(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn('local zone = if cinder then "cinder" elseif submerged then "abyss" else nil', s)
        self.assertIn("if not zone then\n\t\treturn\n\tend", s)
        stopall = s[s.index("function ZoneSoundscape.stop()"):]
        self.assertIn("for _, sound in beds do", stopall)
        self.assertIn("sound:Destroy()", stopall)
        self.assertIn("beds = {}", stopall)
        self.assertIn("started = false", stopall)


if __name__ == "__main__":
    unittest.main()
