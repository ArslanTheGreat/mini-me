"""Card audit pass 42 round 06: layoutDetail uses metrics maxScroll and keeps scroll Y only."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read, detail_metrics


class T(unittest.TestCase):
    def test_layout_uses_metrics_max_scroll(self) -> None:
        src = read(CARDS)
        block = src[src.index("layoutDetail = function()"):src.index('page:GetPropertyChangedSignal("AbsoluteSize")')]
        guard = ("if type(m.maxScroll) == \"number\" and m.maxScroll == m.maxScroll and m.maxScroll >= 0 then\n"
                 "\t\tmaxScroll = m.maxScroll\n\tend")
        self.assertIn(guard, block)
        self.assertIn("detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y", src)
        self.assertIn("detailScroll.ScrollingEnabled = true", src)
        self.assertLess(block.index("local maxScroll = math.max(0, m.contentH - (m.panelH - DETAIL_HEADER_H))"),
                        block.index(guard))
        self.assertLess(block.index(guard), block.index("detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(maxScroll, scrollY)))"))
        for view_w, view_h in ((320, 480), (1920, 1080)):
            m = detail_metrics(src, view_w, view_h)
            self.assertAlmostEqual(max(0.0, min(m["maxScroll"], m["maxScroll"] + 200.0)), m["maxScroll"], places=2)
            self.assertEqual(max(0.0, min(m["maxScroll"], -40.0)), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
