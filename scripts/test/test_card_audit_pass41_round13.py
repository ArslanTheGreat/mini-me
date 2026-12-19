"""Card audit pass 41 round 13: the card detail scrolls on the vertical axis only."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_detail_scroll_vertical(self) -> None:
        src = read(CARDS)
        block = src[src.index('detailScroll = Instance.new("ScrollingFrame")'):src.index("detailContent = Instance.new(\"Frame\")")]
        self.assertIn("detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y", block)
        self.assertIn("detailScroll.ScrollBarThickness = 4", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
