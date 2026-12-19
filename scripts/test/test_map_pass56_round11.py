"""Map audit pass 56 round 11: DayCycle drift ignores FogEnd GlobalShadows ShadowSoftness (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass56Round11(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('or math.abs(Lighting.FogEnd - 1200) > 0.5', s, str(p))
            self.assertIn('or Lighting.GlobalShadows ~= true', s, str(p))
            self.assertIn('or math.abs(Lighting.ShadowSoftness - 0.3) > 0.01', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
