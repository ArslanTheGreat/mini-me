"""Pass 62 round 13: B during a reveal still toggles cardsOn but hidden cards wait until the reveal closes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_b_during_reveal_after_page_closed(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = b_handler_src(src)
        self.assertIn("if overlayOpen() and not revealOverlayOpen() then\n\t\t\treturn\n\t\tend", block)
        self.assertIn("local show = cardsOn and not overlayOpen()", block)
        self.assertIn("if cardsOn then", block)
        self.assertIn("table.clear(smoothed)", block)
        self.assertLess(block.index("if cardsOn then"), block.index("table.clear(smoothed)"))
        self.assertIn("applyCardVisibility()", block)
        self.assertNotIn("playReveal", block)
        self.assertNotIn("endReveal", block)
        run = between(src, "RunService.RenderStepped:Connect(function(dt)", 'print(string.format("[Companions] %d floating cards')
        self.assertIn("if c.gui.Enabled ~= show then\n\t\t\t\tc.gui.Enabled = show\n\t\t\tend", run)

if __name__ == "__main__":
    unittest.main(verbosity=2)
