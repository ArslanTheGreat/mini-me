"""Pass 61 round 13: touch end records the drag time and clears the tracked input cleanly."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_touch_end_cooldown_stamp(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = between(src, "UserInputService.InputEnded:Connect(function(input)", "local CARD_TAP_DEBOUNCE = 0.45")
        self.assertIn("if touchDragMoved then\n\t\t\ttouchDragEndedAt = os.clock()\n\t\tend", block)
        self.assertIn("touchDragStart = nil", block)
        self.assertIn("touchDragInput = nil", block)
        self.assertLess(block.index("touchDragEndedAt = os.clock()"), block.index("touchDragStart = nil"))
        self.assertLess(block.index("touchDragStart = nil"), block.index("touchDragInput = nil"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
