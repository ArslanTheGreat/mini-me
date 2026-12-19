"""Map audit pass 58 round 1: border cinder and submerged conflict picks one zone by position (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round01(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local function border_zone(point)", s)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn("if cinder and submerged then", refresh)
        self.assertIn("zone = border_zone(point)", refresh)
        self.assertIn("local point = root_position()", refresh)


if __name__ == "__main__":
    unittest.main()
