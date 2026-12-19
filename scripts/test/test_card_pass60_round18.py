"""Pass 60 round 18: refreshAllNow closes an open detail cleanly when her girl is gone."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_refresh_closes_missing_detail(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = refresh_src(src)
        self.assertIn("local detailStillReal = false", refresh)
        self.assertIn("detailStillReal = girlById(detailGirlId) ~= nil", refresh)
        self.assertIn("if not detailStillReal then", refresh)
        self.assertIn('detailTitle.Text = "CARD"', refresh)
        self.assertIn("detail.Visible = false", refresh)
        self.assertIn("detailCard:ClearAllChildren()", refresh)
        self.assertIn("detailPage:ClearAllChildren()", refresh)
        self.assertIn("detailScroll.CanvasPosition = Vector2.new(0, 0)", refresh)

if __name__ == "__main__":
    unittest.main(verbosity=2)
