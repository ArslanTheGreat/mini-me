"""Pass 61 round 04: a party edge card also claims one tap and releases after detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_edge_card_double_tap_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = edge_handler_src(src)
        for token in ("if touchDragMoved then", "if touchDragCooldown() then", "if not claimCardTap(girl.id) then", "openDetail(girl)", "releaseCardTap()"):
            self.assertIn(token, block, token)
        self.assertLess(block.index("if touchDragMoved then"), block.index("if not claimCardTap(girl.id) then"))
        self.assertLess(block.index("openDetail(girl)"), block.index("releaseCardTap()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
