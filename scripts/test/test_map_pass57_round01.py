"""Map audit pass 57 round 01:     def test_fix(self): (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GaleWind.luau"
MAP = ROOT / "projects/hidden-gems/Client/GaleWind.luau"
TD = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
DC = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass57Round01(unittest.TestCase):
    def test_fix(self):
        for p in (BETA, MAP):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("then payload else {} end", s, str(p))
            self.assertIn('payload = if type(payload) == "table" then payload else {}', s, str(p))
            self.assertIn("function Gale.play(payload: any): boolean", s, str(p))


if __name__ == "__main__":
    unittest.main()
