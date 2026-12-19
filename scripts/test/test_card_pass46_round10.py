"""Pass 46 round 10: a drag from a card or empty space scrolls, and only a short tap opens the card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_drag_from_card_or_empty_space(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local TOUCH_DRAG_PX = 12", src)
        tracker = src[src.index("local TOUCH_DRAG_PX = 12"):src.index("local touchDragStart = nil")]
        self.assertIn("TOUCH_DRAG_PX", tracker)
        self.assertIn("local touchDragStart = nil", src)
        self.assertIn("local touchDragMoved = false", src)
        clip = src[src.index("local function touchDragExceeded(position)"):src.index("local touchDragStart = nil")] if "local function touchDragExceeded" in src else ""
        self.assertIn("math.abs", clip)
        self.assertIn("TOUCH_DRAG_PX", clip)
        self.assertIn("scroll.BackgroundTransparency = 0.25", src)
        self.assertIn("button.ZIndex = 40", src)
        self.assertIn("if touchDragMoved then", src)
        self.assertIn("UserInputService.InputChanged:Connect", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
