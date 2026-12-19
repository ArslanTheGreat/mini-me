"""Pass 61 round 20: after talk close and page close the B overlay and talk box state are clean."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_no_stuck_prompt_or_b_key(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = open_page_src(src)
        close = close_page_src(src)
        self.assertIn("closeTalkPrompt()", fn)
        self.assertIn('if playerGui:GetAttribute("EdgeMenu") == "CARDS" then', close)
        self.assertIn('playerGui:SetAttribute("EdgeMenu", nil)', close)
        self.assertLess(fn.index("closeTalkPrompt()"), fn.index("page.Visible = true"))
        talk = read(ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau")
        self.assertIn('box:SetAttribute("TalkOpen", false)', talk)
        self.assertIn("box.Visible = false", talk)
        comp = read(COMP)
        self.assertIn("if overlayOpen() and not revealOverlayOpen() then", comp)

if __name__ == "__main__":
    unittest.main(verbosity=2)
