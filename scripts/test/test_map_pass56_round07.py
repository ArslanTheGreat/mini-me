"""Map audit pass 56 round 07: AreaLight SpotLight accepts negative or huge Brightness Range Angle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau", ROOT / "projects/hidden-gems/Server/AreaLight.luau"]

class MapPass56Round07(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('if brightness < 0 or brightness > 20 or range <= 0 or range > 200 then', s, str(p))
            self.assertIn('if angle ~= nil and (angle < 0 or angle > 180) then', s, str(p))
            self.assertIn('angle = math.clamp(angle, 0, 180)', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
