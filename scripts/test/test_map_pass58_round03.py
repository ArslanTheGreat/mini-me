"""Map audit pass 58 round 3: border returns one zone name and zone beds cover street and indoor (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round03(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn('street = { "street" }', s)
        self.assertIn('indoor = { "indoor" }', s)
        border = s[s.index("local function border_zone(point)"):s.index("local function tween_volume")]
        self.assertIn('if near == true then return "cinder" end', border)
        self.assertIn('if near == false then return "abyss" end', border)
        self.assertNotIn('return "cinder", "abyss"', border)


if __name__ == "__main__":
    unittest.main()
