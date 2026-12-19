"""Map audit pass 58 round 6: street and indoor beds use existing looped cues with own speeds (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round06(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn('street = "SkyWind"', s)
        self.assertIn('indoor = "ForestBirds"', s)
        self.assertIn("street = 0.35", s)
        self.assertIn("indoor = 0.9", s)
        layers = s[s.index("local layerIds = {"):s.index("local speeds = {")]
        self.assertIn('street = "SkyWind"', layers)
        self.assertIn('indoor = "ForestBirds"', layers)


if __name__ == "__main__":
    unittest.main()
