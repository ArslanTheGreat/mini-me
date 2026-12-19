"""Pass 43 round 08: layoutDetail reasserts vertical-only scrolling on every layout."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_detail_scroll_flags_reasserted(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        layout = src[src.index("layoutDetail = function()"):src.index("page:GetPropertyChangedSignal")]
        self.assertIn("detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y", layout)
        self.assertIn("detailScroll.ScrollingEnabled = true", layout)
        self.assertLess(layout.index("detailScroll.CanvasSize = UDim2.new(0, 0, 0, m.contentH)"),
                        layout.index("detailScroll.ScrollingEnabled = true"))
        self.assertLess(layout.index("detailScroll.ScrollingEnabled = true"),
                        layout.index("local maxScroll = math.max"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
