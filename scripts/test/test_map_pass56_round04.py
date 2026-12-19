"""Map audit pass 56 round 04: TravelDoors portal loop writes missing rift effects (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]

class MapPass56Round04(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('if r.rimLight and r.rimLight:IsA("PointLight") and r.rimLight.Parent then', s, str(p))
            self.assertIn('if r.floorLight and r.floorLight:IsA("PointLight") and r.floorLight.Parent then', s, str(p))
            self.assertIn('if r.hum and r.hum:IsA("Sound") and r.hum.Parent then', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
