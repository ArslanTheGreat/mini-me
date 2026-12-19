"""Pass 61 round 01: one card tap at a time with a debounce and an in-flight lock."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_card_tap_claim_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = card_tap_src(src)
        for token in ("local CARD_TAP_DEBOUNCE = 0.45", "local cardTapBusy = false", "local cardTapLastId = nil", "local cardTapToken = 0", "local function claimCardTap(girlId): boolean", "if cardTapBusy then\n\t\treturn false\n\tend", "if detail and detail.Visible then\n\t\treturn false\n\tend", "if girlId == cardTapLastId and now - cardTapLastAt < CARD_TAP_DEBOUNCE then", "task.delay(1, function()", "local function releaseCardTap()"):
            self.assertIn(token, block, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
