"""Pass 44 round 16: closePage resets collection scroll through a guarded helper from mid-grid."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_reset_collection_scroll_helper(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        self.assertIn("local function resetCollectionScroll()", src)
        helper = src[src.index("local function resetCollectionScroll()"):src.index("closePage = function()")]
        for token in (
            "if scroll and scroll.CanvasPosition.Y ~= 0 then",
            "scroll.CanvasPosition = Vector2.new(0, 0)",
        ):
            self.assertIn(token, helper, token)
        block = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertIn("if scroll then scroll.CanvasPosition = Vector2.zero end", block)
        self.assertIn("resetCollectionScroll()", block)
        self.assertLess(block.index("if scroll then scroll.CanvasPosition = Vector2.zero end"), block.index("resetCollectionScroll()"))
        self.assertLess(block.index("resetCollectionScroll()"), block.index('if playerGui:GetAttribute("EdgeMenu") == "CARDS" then'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
