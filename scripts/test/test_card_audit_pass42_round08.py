"""Card audit pass 42 round 08: closePage clears the detail card and page and resets detail scroll."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read


class T(unittest.TestCase):
    def test_close_page_clears_detail_holders_and_scroll(self) -> None:
        src = read(CARDS)
        block = src[src.index("closePage = function()"):src.index("local function openPage()")]
        for token in (
            "page.Visible = false",
            "if detail then\n\t\tdetail.Visible = false\n\tend",
            "detailGirlId = nil",
            "if detailCard then detailCard:ClearAllChildren() end",
            "if detailPage then detailPage:ClearAllChildren() end",
            "if detailScroll then detailScroll.CanvasPosition = Vector2.zero end",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("detailGirlId = nil"), block.index("if detailCard then detailCard:ClearAllChildren() end"))
        self.assertLess(block.index("if detailPage then detailPage:ClearAllChildren() end"),
                        block.index("if detailScroll then detailScroll.CanvasPosition = Vector2.zero end"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
