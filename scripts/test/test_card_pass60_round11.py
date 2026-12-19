"""Pass 60 round 11: revealOverlayOpen detects only the reveal overlay on PlayerGui."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_reveal_overlay_helper(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        helper = reveal_overlay_src(src)
        self.assertIn('if pg:GetAttribute("HG_RevealCardOpen") == true then', helper)
        self.assertIn('local girlCards = pg:FindFirstChild("GirlCards")', helper)
        self.assertIn('local reveal = girlCards:FindFirstChild("Reveal")', helper)
        self.assertIn('if reveal and reveal:IsA("GuiObject") and reveal.Visible == true then', helper)
        self.assertNotIn("HG_TalkOpen", helper)
        self.assertNotIn("EdgeMenu", helper)

if __name__ == "__main__":
    unittest.main(verbosity=2)
