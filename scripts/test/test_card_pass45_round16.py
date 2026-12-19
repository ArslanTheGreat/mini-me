"""Pass 45 round 16: companion phone and wide cards stay clear of the top HUD and bottom bar."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror, projected_rect


class T(unittest.TestCase):
    def test_safe_band_placement(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local CARD_W_SCALE = 4.0", src)
        self.assertIn("local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W", src)
        self.assertIn("local PHONE_OFFSET_X = 13 / 5", src)
        self.assertIn("local function viewportOffset(index, viewW)", src)
        phone = projected_rect((2.6, -1.7, 5.8), 320, 480)
        self.assertGreaterEqual(phone[1], 52.0)
        self.assertLessEqual(phone[3], 422.0)
        for w, h in ((1280, 720), (1920, 1080)):
            rect = projected_rect((4.8, -1.7, 5.8), w, h)
            self.assertGreaterEqual(rect[1], 52.0)
            self.assertLessEqual(rect[3], h - 58.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
