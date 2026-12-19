"""Pass 43 round 15: collection layout clamps scroll position after resizing the scroll area."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_filters_scroll_clamp(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        block = src[src.index("local function layoutFilters()"):src.index("local boundCamera = nil")]
        for token in (
            "local canvasH = (scroll.CanvasSize and scroll.CanvasSize.Y and scroll.CanvasSize.Y.Offset) or 0",
            "local viewH = (scroll.AbsoluteSize and scroll.AbsoluteSize.Y) or 0",
            "local limit = math.max(0, canvasH - viewH)",
            "local cur = scroll.CanvasPosition.Y",
            "if cur ~= cur or cur == math.huge or cur == -math.huge then",
            "scroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(limit, cur)))",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, scrollH)"),
                        block.index("scroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(limit, cur)))"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
