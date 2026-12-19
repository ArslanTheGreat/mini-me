"""Pass 61 round 11: a drag end starts a short tap cooldown."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_touch_cooldown_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = touch_tracker_src(src)
        for token in ("local TOUCH_TAP_COOLDOWN = 0.15", "local touchDragInput = nil", "local touchDragEndedAt = -math.huge", "local function touchDragCooldown(): boolean", "if touchDragMoved then\n\t\treturn true\n\tend", "return os.clock() - touchDragEndedAt < TOUCH_TAP_COOLDOWN"):
            self.assertIn(token, block, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
