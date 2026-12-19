"""Map audit pass 56 round 17: RusticLook AIR values written without finite clamp (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau", ROOT / "projects/hidden-gems/Server/RusticLook.luau"]

class MapPass56Round17(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local function airNumber(value, fallback, lo, hi)', s, str(p))
            self.assertIn('air.Density = airNumber(Look.AIR.density, 0.26, 0, 1)', s, str(p))
            self.assertIn('air.Haze = airNumber(Look.AIR.haze, 2.6, 0, 10)', s, str(p))
            self.assertIn('air.Glare = airNumber(Look.AIR.glare, 0, 0, 10)', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
