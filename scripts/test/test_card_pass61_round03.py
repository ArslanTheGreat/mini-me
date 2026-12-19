"""Pass 61 round 03 (refreshed pass 62): a locked grid card tap is ignored and opens nothing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_locked_grid_double_tap_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = locked_grid_handler_src(src)
        for token in ("if touchDragMoved then", "if touchDragCooldown() then", "-- Pass 62: a locked card absorbs the tap and opens nothing.", "return"):
            self.assertIn(token, block, token)
        self.assertLess(block.index("-- Pass 62: a locked card absorbs the tap and opens nothing."), block.index("if touchDragMoved then"))
        self.assertLess(block.index("if touchDragMoved then"), block.index("if touchDragCooldown() then"))
        self.assertLess(block.index("if touchDragCooldown() then"), block.rindex("return"))
        self.assertNotIn("openDetail(girl)", block, "pass 62: locked tap opens nothing")
        self.assertNotIn("claimCardTap(girl.id)", block)
        self.assertNotIn("releaseCardTap()", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
