"""Pass 44 round 07: reopening the same card resets a NaN or infinite scroll position."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_same_card_scroll_guard(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        start = block.index("if sameGirl then")
        guard = block[start:block.index("\tlayoutDetail()", start)]
        for token in (
            "local sameY = detailScroll.CanvasPosition.Y",
            "if sameY ~= sameY or sameY == math.huge or sameY == -math.huge then",
            "detailScroll.CanvasPosition = Vector2.new(0, 0)",
        ):
            self.assertIn(token, guard, token)
        self.assertLess(block.index("if not sameGirl then\n\t\tdetailScroll.CanvasPosition = Vector2.zero\n\tend"),
                        block.index("if sameGirl then"))
        self.assertLess(block.index("if sameGirl then"), block.index("\tlayoutDetail()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
