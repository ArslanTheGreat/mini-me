"""Pass 46 round 08: detail scroll flings stop at the top and bottom with no elastic overscroll."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_detail_scroll_stops_at_ends(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.scrollClamp = scrollClamp", art)
        helper = art[art.index("local function scrollClamp(value, contentH, viewH)"):art.index("CardArt.scrollClamp = scrollClamp")]
        for token in ("math.max(0", "math.min(", "maxScroll"):
            self.assertIn(token, helper, token)
        block = src[src.index("detailScroll = Instance.new(\"ScrollingFrame\")"):src.index("detailContent = Instance.new(\"Frame\")")]
        self.assertIn("detailScroll.ElasticBehavior = Enum.ElasticBehavior.Never", block)
        self.assertIn("detailScroll.ScrollingEnabled = true", block)
        layout = src[src.index("layoutDetail = function()"):src.index("page:GetPropertyChangedSignal(\"AbsoluteSize\")")]
        self.assertIn("CardArt.scrollClamp", layout)
        self.assertIn("detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(maxScroll, scrollY)))", layout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
