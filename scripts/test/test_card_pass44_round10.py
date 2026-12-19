"""Pass 44 round 10: applyCardVisibility owns the redraw show and slot limit together."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_apply_visibility_redraw(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function applyCardVisibility()", src)
        helper = src[src.index("local function applyCardVisibility()"):src.index("-- ---------------------------------------------------------------- refresh")]
        for token in (
            "local show = cardsOn and not overlayOpen()",
            "local limit = cardViewportSlots()",
            "c.gui.Enabled = show and i <= limit",
        ):
            self.assertIn(token, helper, token)
        redraw = src[src.index("local function redraw()"):src.index("local function refresh()")]
        self.assertIn("applyCardVisibility()", redraw)
        self.assertLess(redraw.index("for i, c in ipairs(cards) do"), redraw.index("applyCardVisibility()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
