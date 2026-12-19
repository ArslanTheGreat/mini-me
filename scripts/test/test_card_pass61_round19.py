"""Pass 61 round 19: talk close uses TalkBox.hide and never writes HG_TalkOpen in the card client."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_talk_close_no_attribute_writer(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("closeTalkPrompt()", open_page_src(src))
        self.assertNotIn('SetAttribute("HG_TalkOpen"', src)
        self.assertIn("pcall(talkBox.hide)", talk_close_src(src))
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        helper = between(comp, "local function revealOverlayOpen(): boolean", "local function cardsVisible()")
        self.assertNotIn("HG_TalkOpen", helper)

if __name__ == "__main__":
    unittest.main(verbosity=2)
