"""Card audit pass 41 round 14: layoutDetail clamps CanvasPosition to the new content range."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_detail_scroll_clamped_on_layout(self) -> None:
        src = read(CARDS)
        block = src[src.index("layoutDetail = function()"):src.index('page:GetPropertyChangedSignal("AbsoluteSize")')]
        self.assertIn("local maxScroll = math.max(0, m.contentH - (m.panelH - DETAIL_HEADER_H))", block)
        self.assertIn("local scrollY = detailScroll.CanvasPosition.Y", block)
        self.assertIn("detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(maxScroll, scrollY)))", block)
        self.assertLess(block.index("detailScroll.CanvasSize = UDim2.new(0, 0, 0, m.contentH)"),
                        block.index("local maxScroll = math.max(0, m.contentH"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
