"""Target 4 B hide hides all three cards and keeps the same card list and slots."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_b_hide_three(self) -> None:
        report_text(self)
        src = comp()
        b = between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect")
        self.assertIn("cardsOn = not cardsOn", b)
        self.assertIn("if cardsOn then", b)
        self.assertIn("local show = cardsOn and not overlayOpen()", b)
        self.assertIn("applyCardVisibility()", b)
        self.assertNotIn("rebuildCards()", b)
        self.assertNotIn("c.part:Destroy()", b)
        off, on, slots_off, slots_on = model_b_roundtrip([True, True, True], [1, 2, 3])
        self.assertEqual(off, [False, False, False])
        self.assertEqual(on, [True, True, True])
        self.assertEqual(slots_off, [1, 2, 3])
        self.assertEqual(slots_on, [1, 2, 3])

if __name__ == "__main__":
    unittest.main(verbosity=2)
