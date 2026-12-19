"""Map audit pass 58 round 2: border pick uses Deepworks base and finite radius (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round02(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local CINDER_RADIUS = 220", s)
        self.assertIn("local function near_cinder(point)", s)
        near = s[s.index("local function near_cinder(point)"):s.index("local function border_zone(point)")]
        self.assertIn("Deepworks.base()", near)
        self.assertIn("dx * dx + dz * dz <= CINDER_RADIUS * CINDER_RADIUS", near)
        self.assertIn("return nil", near)


if __name__ == "__main__":
    unittest.main()
