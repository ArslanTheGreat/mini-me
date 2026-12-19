"""Pass 61 round 18: the reveal guard still runs before closing talk and drawing the page."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_reveal_guard_first(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = open_page_src(src)
        self.assertIn('if (cinema and cinema.Visible) or playerGui:GetAttribute("HG_RevealCardOpen") == true then', fn)
        self.assertLess(fn.index("return false"), fn.index("closeTalkPrompt()"))
        self.assertLess(fn.index("closeTalkPrompt()"), fn.index("page.Visible = true"))
        self.assertLess(fn.index("page.Visible = true"), fn.index("refreshFilterStyles()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
