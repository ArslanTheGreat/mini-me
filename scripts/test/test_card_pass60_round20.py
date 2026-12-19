"""Pass 60 round 20: missing detail cleanup and companion rebuild leave no nil girl and no wrong companion."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_no_nil_girl_or_wrong_companion(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = refresh_src(src)
        open_detail = between(src, "openDetail = function(target)", "function drawPageNow()")
        self.assertIn("detailStillReal = girlById(detailGirlId) ~= nil", refresh)
        self.assertIn("if type(girl) ~= \"table\" or id == nil or not idOk then", open_detail)
        self.assertIn("detail.Visible = false", open_detail)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        san = sanitize_src(comp)
        self.assertIn("if known[id] then", san)
        rebuild = between(comp, "local function rebuildCards()", "-- Pass 169")
        self.assertIn("local girl = girlById(id)", rebuild)
        self.assertIn("if girl and #cards < MAX_CARDS then", rebuild)

if __name__ == "__main__":
    unittest.main(verbosity=2)
