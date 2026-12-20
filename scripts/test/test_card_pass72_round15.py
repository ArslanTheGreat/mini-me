"""Target 4 page hide and close restores all three cards same slots with no duplicate."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_page_roundtrip_model(self) -> None:
        report_text(self)
        cards = [{"id": "mica", "slot": 1}, {"id": "ana", "slot": 2}, {"id": "coby", "slot": 3}]
        opened, slots_open, ids_open = model_overlay_roundtrip(cards, True)
        closed, slots_closed, ids_closed = model_overlay_roundtrip(cards, False)
        self.assertEqual(opened, [False, False, False])
        self.assertEqual(closed, [True, True, True])
        self.assertEqual((slots_open, ids_open), ([1, 2, 3], ["mica", "ana", "coby"]))
        self.assertEqual((slots_closed, ids_closed), ([1, 2, 3], ["mica", "ana", "coby"]))
        src = comp()
        self.assertIn("local function applyCardVisibility()", src)
        self.assertIn("local function enforceSingleCards()", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
