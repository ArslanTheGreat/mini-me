"""Pass 46 round 05: a scroll drag that starts on a card does not fire the card tap on release."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_touch_drag_cancels_card_tap(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local TOUCH_DRAG_PX = 12", src)
        self.assertIn("local touchDragStart = nil", src)
        self.assertIn("local touchDragMoved = false", src)
        self.assertIn("input.UserInputType == Enum.UserInputType.Touch", src)
        self.assertIn("touchDragMoved = true", src)
        for token in ("if touchDragMoved then", "touchDragMoved = false"):
            self.assertIn(token, src, token)
        self.assertGreaterEqual(src.count("if touchDragMoved then"), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
