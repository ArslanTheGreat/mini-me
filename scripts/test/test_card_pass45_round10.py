"""Pass 45 round 10: on 320-430 px phones the lead companion card sits inside the screen, not off the right edge."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror, projected_rect


class T(unittest.TestCase):
    def test_phone_lead_card_inside_viewport(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local PHONE_OFFSET_X = 13 / 5", src)
        self.assertIn("local function viewportOffset(index, viewW)", src)
        self.assertIn("target = r.CFrame * viewportOffset(i, camera and camera.ViewportSize.X or 1280)", src)
        for w, h in ((320, 480), (360, 640), (430, 740)):
            rect = projected_rect((2.6, -1.7, 5.8), w, h)
            self.assertGreaterEqual(rect[0], 8.0, (w, rect))
            self.assertLessEqual(rect[2], w - 8.0, (w, rect))
            self.assertGreaterEqual(rect[1], 12.0, (w, rect))
            self.assertLessEqual(rect[3], h - 12.0, (w, rect))


if __name__ == "__main__":
    unittest.main(verbosity=2)
