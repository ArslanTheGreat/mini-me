"""Map audit pass 56 round 19: DeepWell portal lights leave Shadows enabled and unset Enabled (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/DeepWell.luau", ROOT / "projects/hidden-gems/Server/DeepWell.luau"]

class MapPass56Round19(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('faceLight.Shadows = false', s, str(p))
            self.assertIn('faceLight.Enabled = true', s, str(p))
            self.assertIn('beamLight.Name = "PortalBeamGlow"', s, str(p))
            self.assertIn('beamLight.Shadows = false', s, str(p))
            self.assertIn('beamLight.Enabled = true', s, str(p))
            self.assertIn('signLight.Shadows = false', s, str(p))
            self.assertIn('signLight.Enabled = true', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
