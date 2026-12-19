"""Map audit pass 56 round 03: TravelDoors legacy map lights left enabled (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]

class MapPass56Round03(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local function retireLegacyEffects(parent)', s, str(p))
            self.assertIn('if old:IsA("Light") then', s, str(p))
            self.assertIn('old.Enabled = false', s, str(p))
            self.assertIn('rimLight.Enabled = true', s, str(p))
            self.assertIn('floorLight.Enabled = true', s, str(p))
            self.assertIn('lamp.Enabled = true', s, str(p))
            self.assertIn('retireLegacyEffects(sill)', s, str(p))
            self.assertIn('retireLegacyEffects(gem)', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
