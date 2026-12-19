"""Map audit pass 56 round 20: GreatTreeRoute lookout light Shadows and start rebuild guard (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau", ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"]

class MapPass56Round20(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local started = false', s, str(p))
            self.assertIn('if started then\n\t\treturn count\n\tend', s, str(p))
            self.assertIn('light.Name = "LookoutGlow"', s, str(p))
            self.assertIn('light.Shadows = false', s, str(p))
            self.assertIn('light.Enabled = true', s, str(p))
            self.assertIn('started = true', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
