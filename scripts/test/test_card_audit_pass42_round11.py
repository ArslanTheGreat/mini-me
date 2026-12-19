"""Card audit pass 42 round 11: collection scroll is locked to the vertical axis and enabled."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read


class T(unittest.TestCase):
    def test_collection_scroll_direction_and_bar(self) -> None:
        src = read(CARDS)
        block = src[src.index('local scroll = Instance.new("ScrollingFrame")'):src.index("local scrollRim = Instance.new(\"UIStroke\")")]
        for token in (
            "scroll.ScrollBarThickness = 4",
            "scroll.ScrollingDirection = Enum.ScrollingDirection.Y",
            "scroll.ScrollingEnabled = true",
            "scroll.AutomaticCanvasSize = Enum.AutomaticSize.Y",
            "scroll.CanvasSize = UDim2.new(0, 0, 0, 0)",
            "scrollBarImageColor3" if False else "scroll.ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("scroll.ScrollBarThickness = 4"), block.index("scroll.ScrollingDirection = Enum.ScrollingDirection.Y"))
        self.assertLess(block.index("scroll.ScrollingDirection = Enum.ScrollingDirection.Y"), block.index("scroll.ScrollingEnabled = true"))
        self.assertIn("scrollPad.PaddingRight = UDim.new(0, 6)", src)
        self.assertIn("scrollPad.Parent = scroll", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
