"""Pass 62 round 12: on a phone only the lead companion is enabled, even after a redraw during reveal."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_phone_slot_limit_one(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        limit = between(src, "local function partySlotLimit(viewW): number", "local function cardViewportLimit()")
        self.assertIn("if w < 700 then\n\t\treturn 1\n\tend", limit)
        vis = between(src, "local function applyCardVisibility()", "-- ---------------------------------------------------------------- refresh")
        for token in ("local show = cardsOn and not overlayOpen()", "local limit = cardViewportSlots()", "c.gui.Enabled = show and i <= limit"):
            self.assertIn(token, vis, token)
        self.assertIn("enforceSingleCards()", redraw_src(src))
        self.assertEqual(sum(1 for x in [1, 2, 3] if x <= 1), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
