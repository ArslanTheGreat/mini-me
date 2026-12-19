"""Pass 62 round 14: closing the page mid reveal clears the page menu but keeps the reveal and returns her after it ends."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_page_close_mid_reveal_and_return(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        close = between(client, "closePage = function()", "local function openPage()")
        self.assertIn('if playerGui:GetAttribute("EdgeMenu") == "CARDS" then', close)
        self.assertIn('playerGui:SetAttribute("EdgeMenu", nil)', close)
        self.assertNotIn("endReveal", close)
        self.assertNotIn("HG_RevealCardOpen", close)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        redraw = redraw_src(comp)
        self.assertIn("local show = cardsOn and not overlayOpen()", redraw)
        self.assertIn("show = show and cardsVisible()", redraw)
        self.assertIn("enforceSingleCards()", redraw)

if __name__ == "__main__":
    unittest.main(verbosity=2)
