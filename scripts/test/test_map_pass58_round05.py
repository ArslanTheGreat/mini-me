"""Map audit pass 58 round 5: border falls back to AbyssZone when root position is not finite (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round05(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        border = s[s.index("local function border_zone(point)"):s.index("local function tween_volume")]
        self.assertIn('GetAttribute("AbyssZone") == "cinder"', border)
        self.assertIn('then "cinder" else "abyss"', border)
        self.assertIn("local function finite_position(root)", s)


if __name__ == "__main__":
    unittest.main()
