"""Pass 61 round 14: all three card tap handlers block both active drags and release cooldown."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_all_card_handlers_cooldown(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertEqual(src.count("if touchDragCooldown() then"), 3)
        for block in (edge_handler_src(src), met_grid_handler_src(src), locked_grid_handler_src(src)):
            self.assertIn("if touchDragMoved then", block)
            self.assertIn("if touchDragCooldown() then", block)
            self.assertLess(block.index("if touchDragMoved then"), block.index("if touchDragCooldown() then"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
