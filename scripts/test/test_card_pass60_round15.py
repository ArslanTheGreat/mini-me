"""Pass 60 round 15: talk box and other non-reveal overlays still block the B toggle."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_talk_overlay_still_blocks_b(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        overlay = between(src, "local function overlayOpen(): boolean", "-- ---------------------------------------------------------------- refresh")
        self.assertIn("local function talkFlagOpen(): boolean", overlay)
        self.assertIn('return pg:GetAttribute("HG_TalkOpen")', overlay)
        self.assertIn("if value == true or value == 1 then", overlay)
        helper = reveal_overlay_src(src)
        self.assertNotIn("talkFlagOpen", helper)
        self.assertIn("if overlayOpen() and not revealOverlayOpen() then", b_handler_src(src))
        self.assertIn("cardsOn = not cardsOn", b_handler_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
