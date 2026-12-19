"""Map audit pass 56 round 02: TravelDoors Hum sound slot legacy loop and RollOff (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]

class MapPass56Round02(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('hum.RollOffMaxDistance = 10000', s, str(p))
            self.assertIn('retireLegacyEffects(rift)', s, str(p))
            self.assertIn('old.Looped = false', s, str(p))
            self.assertIn('old.Volume = 0', s, str(p))
            self.assertIn('old:Stop()', s, str(p))
            self.assertIn('if not hum.IsPlaying then', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
