"""Pass 61 round 17: openPage closes the talk prompt after bag close and before EdgeMenu and page draw."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_open_page_closes_talk_before_draw(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = open_page_src(src)
        for token in ("pcall(_G.HG_closePanels)", "pcall(_G.HG_openBag)", "closeTalkPrompt()", 'playerGui:SetAttribute("EdgeMenu", "CARDS")', "page.Visible = true", "syncLayer()", "drawPageNow()"):
            self.assertIn(token, fn, token)
        self.assertLess(fn.index("pcall(_G.HG_openBag)"), fn.index("closeTalkPrompt()"))
        self.assertLess(fn.index("closeTalkPrompt()"), fn.index('playerGui:SetAttribute("EdgeMenu", "CARDS")'))
        self.assertLess(fn.index('playerGui:SetAttribute("EdgeMenu", "CARDS")'), fn.index("page.Visible = true"))
        self.assertLess(fn.index("page.Visible = true"), fn.index("drawPageNow()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
