"""Pass 61 round 12: a second finger during a drag cannot reset the drag start or moved flag."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_multitouch_drag_not_reset(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = between(src, "UserInputService.InputBegan:Connect(function(input, processed)", "UserInputService.InputChanged:Connect(function(input)")
        self.assertIn("if touchDragStart == nil then", block)
        self.assertIn("touchDragStart = input.Position", block)
        self.assertIn("touchDragMoved = false", block)
        self.assertIn("touchDragInput = input", block)
        self.assertLess(block.index("if touchDragStart == nil then"), block.index("touchDragStart = input.Position"))
        self.assertLess(block.index("touchDragMoved = false"), block.index("touchDragInput = input"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
