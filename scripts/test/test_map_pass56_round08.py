"""Map audit pass 56 round 08: AreaLight PointLight accepts negative or huge Brightness Range (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau", ROOT / "projects/hidden-gems/Server/AreaLight.luau"]

class MapPass56Round08(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local function point(name, pos, brightness, range, colour, parent)', s, str(p))
            self.assertIn('if brightness < 0 or brightness > 20 or range <= 0 or range > 200 then', s, str(p))
            self.assertGreaterEqual(s.count("if brightness < 0 or brightness > 20 or range <= 0 or range > 200 then"), 2, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
