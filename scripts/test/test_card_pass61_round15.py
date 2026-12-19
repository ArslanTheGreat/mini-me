"""Pass 61 round 15: a 12 px drag marks the gesture moved and cooldown covers the release frame."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_drag_threshold_and_release_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tracker = touch_tracker_src(src)
        self.assertIn("local TOUCH_DRAG_PX = 12", tracker)
        clip = between(src, "local function touchDragExceeded(position)", "local touchDragStart = nil")
        for token in ("math.abs(dx) > TOUCH_DRAG_PX", "math.abs(dy) > TOUCH_DRAG_PX"):
            self.assertIn(token, clip, token)
        self.assertIn("touchDragEndedAt = os.clock()", tracker)
        self.assertIn("return os.clock() - touchDragEndedAt < TOUCH_TAP_COOLDOWN", tracker)

if __name__ == "__main__":
    unittest.main(verbosity=2)
