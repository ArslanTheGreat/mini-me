"""Map audit pass 56 round 12: DayCycle Atmosphere or Sky create error aborts clock (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau", ROOT / "projects/hidden-gems/Server/DayCycle.luau"]

class MapPass56Round12(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local okAtmos, madeAtmos = pcall(function()', s, str(p))
            self.assertIn('atmos = if okAtmos and madeAtmos and madeAtmos:IsA("Atmosphere") then madeAtmos else nil', s, str(p))
            self.assertIn('local okSky = pcall(function()', s, str(p))
            self.assertIn('if okSky then', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
