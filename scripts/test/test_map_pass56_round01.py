"""Map audit pass 56 round 01: TravelDoors portal config unvalidated (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau", ROOT / "projects/hidden-gems/Server/TravelDoors.luau"]

class MapPass56Round01(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local function clampNumber(value, fallback, lo, hi)', s, str(p))
            self.assertIn('Cfg.portal[key] = clampNumber(Cfg.portal[key], rule[1], rule[2], rule[3])', s, str(p))
            self.assertIn('humRange = { 30, 1, 200 }', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
