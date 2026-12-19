"""Pass 60 round 19: a present detail girl still redraws cleanly after refresh and the cleanup runs first."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_present_detail_redraws_after_cleanup(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = refresh_src(src)
        self.assertIn("if not detailStillReal then", refresh)
        self.assertIn("openDetail(detailGirlId)", refresh)
        self.assertIn("if detail and detail.Visible and detailGirlId ~= nil and (type(detailGirlId) == \"string\"", refresh)
        self.assertLess(refresh.index("if not detailStillReal then"), refresh.index("openDetail(detailGirlId)"))
        open_detail = between(src, "openDetail = function(target)", "function drawPageNow()")
        self.assertIn("detailGirlId = nil", open_detail)
        self.assertIn("detail.Visible = false", open_detail)

if __name__ == "__main__":
    unittest.main(verbosity=2)
