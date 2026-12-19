"""Pass 43 round 16: closing the collection page resets the collection scroll position."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_close_page_resets_grid_scroll(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        block = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertIn("if detailScroll then detailScroll.CanvasPosition = Vector2.zero end", block)
        self.assertIn("if scroll then scroll.CanvasPosition = Vector2.zero end", block)
        self.assertLess(block.index("if detailScroll then detailScroll.CanvasPosition = Vector2.zero end"),
                        block.index("if scroll then scroll.CanvasPosition = Vector2.zero end"))
        self.assertLess(block.index("if scroll then scroll.CanvasPosition = Vector2.zero end"),
                        block.index('if playerGui:GetAttribute("EdgeMenu") == "CARDS" then'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
