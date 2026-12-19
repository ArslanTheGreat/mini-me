"""World pass 9 round 1: QualityClient must declare panelWidth before placePanel reads it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"


class T(unittest.TestCase):
    def test_panel_width_is_a_local_before_place_panel(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            width = s.index("local function panelWidth(): number")
            place = s.index("local function placePanel()")
            self.assertLess(width, place, str(p))
            block = s[place:s.index("paintRow = function()")]
            self.assertIn("panelWidth()", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
