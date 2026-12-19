"""Pass 61 round 05 (refreshed pass 62): the tap lock guards met and edge taps; locked taps open nothing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_single_open_not_zero_or_two(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = card_tap_src(src)
        self.assertLess(block.index("if cardTapBusy then"), block.index("if detail and detail.Visible then"))
        self.assertLess(block.index("if detail and detail.Visible then"), block.index("if girlId == cardTapLastId"))
        self.assertIn("cardTapBusy = true", block)
        self.assertIn("cardTapLastAt = now", block)
        self.assertIn("cardTapLastId = girlId", block)
        self.assertIn("return true", block)
        self.assertIn("cardTapToken += 1", block)
        self.assertEqual(src.count("if not claimCardTap(girl.id) then"), 2)
        self.assertEqual(src.count("releaseCardTap()"), 3)
        lock = src.index("if not girl.met and girl.id ~= nil")
        branch = src[lock:src.index("clampCollectionScroll()", lock)]
        self.assertNotIn("claimCardTap(girl.id)", branch)
        self.assertNotIn("releaseCardTap()", branch)
        self.assertNotIn("openDetail(girl)", branch)

if __name__ == "__main__":
    unittest.main(verbosity=2)
