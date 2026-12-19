"""Card audit pass 41 round 15: refreshing the same open detail keeps its scroll position."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_same_girl_scroll_preserved(self) -> None:
        src = read(CARDS)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertIn("local sameGirl = detail.Visible and detailGirlId == girl.id", block)
        self.assertLess(block.index("local sameGirl = detail.Visible and detailGirlId == girl.id"),
                        block.index("detailGirlId = girl.id"))
        self.assertIn("if not sameGirl then\n\t\tdetailScroll.CanvasPosition = Vector2.zero\n\tend", block)
        self.assertLess(block.index("if not sameGirl then"), block.index("layoutDetail()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
